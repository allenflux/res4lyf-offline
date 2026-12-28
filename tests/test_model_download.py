import asyncio
from io import BytesIO
from pathlib import Path
import importlib.util
import unittest
from unittest.mock import AsyncMock, MagicMock, patch


spec = importlib.util.spec_from_file_location("model_download", Path(__file__).resolve().parents[1] / "_download.py")
net = importlib.util.module_from_spec(spec)
spec.loader.exec_module(net)


class ModelDownloads(unittest.IsolatedAsyncioTestCase):
    def client(self, status):
        session = MagicMock()
        response = MagicMock()
        session.get.return_value.__aenter__.return_value = response
        response.status = status
        response.content_length = None
        return session, response

    async def test_address_change_after_lookup(self):
        with patch.object(net.socket, "socket") as create:
            with self.assertRaises(ValueError):
                net.public_socket((2, 1, 6, "", ("127.0.0.1", 443)))
            create.assert_not_called()

    async def test_resolver_rejects_nonpublic_answers(self):
        resolver = net.PublicResolver(asyncio.get_running_loop())
        await resolver.close()
        resolver.delegate = AsyncMock()
        resolver.delegate.resolve.return_value = [{"host": "127.0.0.1"}]
        with self.assertRaises(ValueError):
            await resolver.resolve("source.example", 443)
        await resolver.close()

    async def test_redirect_rechecked(self):
        session, response = self.client(302)
        response.headers = {"Location": "https://other.example/data"}
        with patch.object(asyncio.get_running_loop(), "getaddrinfo", side_effect=[
            [(2, 1, 6, "", ("8.8.8.8", 443))], [(2, 1, 6, "", ("::1", 443))]
        ]):
            with self.assertRaises(ValueError):
                await net.copy_response("https://source.example", BytesIO(), None, session)
        self.assertEqual(session.get.call_count, 1)

    async def test_progress_and_body_limit(self):
        session, response = self.client(200)
        response.content_length = 4
        response.content.iter_chunked.return_value.__aiter__.return_value = [b"12", b"34"]
        output, progress = BytesIO(), AsyncMock()
        with patch.object(net, "validate", AsyncMock()):
            await net.copy_response("https://source.example", output, progress, session)
            self.assertEqual(output.getvalue(), b"1234")
            progress.assert_awaited_with(100)
            response.content_length = None
            with patch.object(net, "MAX_BYTES", 3), self.assertRaises(ValueError):
                await net.copy_response("https://source.example", BytesIO(), None, session)
