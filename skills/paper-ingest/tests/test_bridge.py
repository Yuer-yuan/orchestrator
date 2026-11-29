import http.client
import json
from pathlib import Path
import sys
import tempfile
from threading import Thread
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from bridge import make_server
from capture_html import FORMAT


class BridgeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.directory = tempfile.TemporaryDirectory()
        cls.root = Path(cls.directory.name)
        cls.server, cls.token = make_server(cls.root, port=0, token="local-test-token")
        cls.worker = Thread(target=cls.server.serve_forever, daemon=True)
        cls.worker.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.worker.join(timeout=2)
        cls.directory.cleanup()

    def request(self, payload, *, token=None, origin=None):
        connection = http.client.HTTPConnection("127.0.0.1", self.server.server_port, timeout=5)
        headers = {"Content-Type": "application/json", "X-Paper-Ingest-Token": token or self.token}
        if origin:
            headers["Origin"] = origin
        try:
            connection.request("POST", "/ingest", json.dumps(payload).encode(), headers)
            response = connection.getresponse()
            return response.status, json.loads(response.read()), dict(response.getheaders())
        finally:
            connection.close()

    def test_only_loopback_and_paired_capture_can_write(self):
        before = set(self.root.iterdir())
        self.assertEqual(self.server.server_address[0], "127.0.0.1")
        self.assertEqual(self.request({}, token="wrong")[0], 403)
        self.assertEqual(self.request({}, token="\u00e9")[0], 403)
        self.assertEqual(self.request({}, origin="https://unrelated.example")[0], 403)
        self.assertEqual(set(self.root.iterdir()), before)

    def test_malformed_capture_returns_error_without_writing(self):
        before = set(self.root.iterdir())
        self.assertEqual(self.request([])[0], 400)
        self.assertEqual(self.request({"format": "unknown"})[0], 400)
        self.assertEqual(set(self.root.iterdir()), before)

    def test_extension_capture_converts_and_validates_entire_bundle(self):
        capture = {"format": FORMAT, "title": "Local paper", "url": "https://example.org/paper",
                   "html": "<article><h1>Local paper</h1><p>" + "Scientific article text. " * 20 + "</p><img src='unavailable.png'></article>",
                   "assets": [], "warnings": []}
        status, result, headers = self.request(capture, origin="chrome-extension://" + "a" * 32)
        self.assertEqual(status, 200)
        self.assertTrue(result["ok"])
        self.assertTrue(result["validation"]["ok"])
        self.assertIn("Access-Control-Allow-Origin", headers)
        markdown = Path(result["markdown"])
        self.assertTrue(markdown.is_relative_to(self.root))
        self.assertIn("Scientific article text.", markdown.read_text())
        self.assertNotIn("unavailable.png", markdown.read_text())


if __name__ == "__main__":
    unittest.main()
