"""Validate every HTTP hop and the actual socket address on owned sessions."""
import asyncio
from ipaddress import ip_address
import inspect
import socket
import time

import aiohttp
from yarl import URL


MAX_BYTES = 1024 ** 3
MAX_SECONDS = 300
MAX_REDIRECTS = 5


def require_public(address):
    ip = ip_address(address)
    ip = getattr(ip, "ipv4_mapped", None) or ip
    if not ip.is_global or ip.is_multicast or ip.is_reserved:
        raise ValueError("A public unicast address is required")


def public_socket(addr_info):
    family, kind, proto, _, address = addr_info
    require_public(address[0])
    return socket.socket(family, kind, proto)


class PublicResolver(aiohttp.abc.AbstractResolver):
    """Validate the actual connector answers on aiohttp before 3.12."""

    def __init__(self, loop):
        self.delegate = aiohttp.resolver.DefaultResolver(loop=loop)

    async def resolve(self, host, port=0, family=socket.AF_INET):
        records = await self.delegate.resolve(host, port, family)
        for record in records:
            require_public(record["host"])
        return records

    async def close(self):
        await self.delegate.close()


def connector_for(loop):
    if "socket_factory" in inspect.signature(aiohttp.TCPConnector).parameters:
        return aiohttp.TCPConnector(loop=loop, socket_factory=public_socket)
    return aiohttp.TCPConnector(loop=loop, resolver=PublicResolver(loop))


async def validate(url):
    if url.scheme not in {"http", "https"} or not url.host or url.user is not None or url.password is not None:
        raise ValueError("Expected an HTTP(S) URL without user information")
    records = await asyncio.get_running_loop().getaddrinfo(url.raw_host, url.port, type=socket.SOCK_STREAM)
    if not records:
        raise ValueError("No address available")
    for record in records:
        require_public(record[4][0])


async def copy_response(url, stream, update_callback, session):
    target = URL(url)
    deadline = time.monotonic() + MAX_SECONDS
    for hop in range(MAX_REDIRECTS + 1):
        await asyncio.wait_for(validate(target), timeout=deadline - time.monotonic())
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError("Download deadline exceeded")
        timeout = aiohttp.ClientTimeout(total=remaining, connect=15, sock_read=30)
        async with session.get(target, timeout=timeout, allow_redirects=False,
                               headers={"Accept-Encoding": "identity"}) as response:
            if response.status in {301, 302, 303, 307, 308}:
                location = response.headers.get("Location")
                if not location or hop == MAX_REDIRECTS:
                    raise ValueError("Invalid or excessive redirects")
                next_url = target.join(URL(location))
                if target.scheme == "https" and next_url.scheme != "https":
                    raise ValueError("HTTPS downgrade refused")
                target = next_url
                continue
            if response.status != 200:
                response.raise_for_status()
                raise ValueError("Expected HTTP 200 for a complete model download")
            if "Content-Range" in response.headers:
                raise ValueError("Partial model response")
            if response.headers.get("Content-Encoding", "identity").lower() != "identity":
                raise ValueError("Expected an unencoded model response")
            size = response.content_length
            if size and size > MAX_BYTES:
                raise ValueError("Download exceeds byte limit")
            total = 0
            reported = 0.0
            async for chunk in response.content.iter_chunked(65536):
                total += len(chunk)
                if total > MAX_BYTES:
                    raise ValueError("Download exceeds byte limit")
                if time.monotonic() > deadline:
                    raise TimeoutError("Download deadline exceeded")
                if size is not None and total > size:
                    raise ValueError("Model exceeds the declared length")
                stream.write(chunk)
                if update_callback and size:
                    fraction = round(total / size, 2)
                    if reported < fraction < 1.0:
                        await update_callback(fraction)
                        reported = fraction
            if total == 0 or (size is not None and total != size):
                raise ValueError("Empty or incomplete model download")
            if update_callback and size:
                await update_callback(1.0)
            return
