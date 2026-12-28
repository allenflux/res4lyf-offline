import asyncio
from io import BytesIO
from pathlib import Path
import importlib.util
import sys
import tempfile
from types import ModuleType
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
        response.headers = {}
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
            self.assertEqual([c.args[0] for c in progress.await_args_list], [0.5, 1.0])
            response.content_length = None
            with patch.object(net, "MAX_BYTES", 3), self.assertRaises(ValueError):
                await net.copy_response("https://source.example", BytesIO(), None, session)

    async def transfer(self, status, chunks, size=None, headers=None):
        # Exercise the public file wrapper. Only stub unrelated ComfyUI imports.
        package = ModuleType("model_test")
        package.__path__ = [str(Path(__file__).resolve().parents[1])]
        comfy = ModuleType("comfy")
        comfy.model_sampling = MagicMock()
        with patch.dict(sys.modules, {
            "model_test": package, "model_test._download": net, "server": MagicMock(),
            "comfy": comfy, "comfy.samplers": MagicMock(), "comfy.model_sampling": comfy.model_sampling,
        }), patch("logging.getLogger", return_value=MagicMock()):
            from model_test.res4lyf import download_to_file
            session, response = self.client(status)
            response.headers = headers or {}
            response.content_length = size
            response.content.iter_chunked.return_value.__aiter__.return_value = chunks
            with patch.object(net, "validate", AsyncMock()):
                await download_to_file("https://source.example/model", self.destination,
                                       is_ext_subpath=False, session=session)

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.destination = Path(folder.name) / "model.bin"
        self.destination.write_bytes(b"original")

    def check_directory(self, expected):
        self.assertEqual(self.destination.read_bytes(), expected)
        self.assertEqual(list(self.destination.parent.iterdir()), [self.destination])

    async def test_no_content_preserves_existing_model(self):
        with self.assertRaises(ValueError):
            await self.transfer(204, [])
        self.check_directory(b"original")

    async def test_empty_ok_preserves_existing_model(self):
        for size in (None, 0):
            with self.subTest(size=size), self.assertRaises(ValueError):
                await self.transfer(200, [], size)
            self.check_directory(b"original")

    async def test_partial_preserves_existing_model(self):
        for status in (206, 200):
            with self.subTest(status=status), self.assertRaises(ValueError):
                await self.transfer(status, [b"part"], 4, {"Content-Range": "bytes 0-3/8"})
            self.check_directory(b"original")

    async def test_length_mismatch_preserves_existing_model(self):
        for size in (3, 5):
            with self.subTest(size=size), self.assertRaises(ValueError):
                await self.transfer(200, [b"part"], size)
            self.check_directory(b"original")

    async def test_success_publishes_and_cleans_up(self):
        for size in (4, None):
            await self.transfer(200, [b"12", b"34"], size)
            self.check_directory(b"1234")
