#!/usr/bin/env python3
"""Optional loopback-only HTML capture → reading-bundle bridge."""
import argparse
from datetime import datetime, timezone
import hmac
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import re
import secrets
import socket
import tempfile
import uuid

from capture_html import FORMAT
from html_to_md import convert_html
from io_contract import emit, run_main
from verify_bundle import verify_bundle

MAX_REQUEST = 64 * 1024 * 1024


def make_server(output_root, port=8765, token=None):
    output_root = Path(output_root).expanduser().absolute()
    output_root.mkdir(parents=True, exist_ok=True)
    token = token or secrets.token_urlsafe(24)

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass  # Do not log paper contents, URLs, or the connection token.

        def origin_allowed(self):
            origin = self.headers.get("Origin")
            return not origin or bool(re.fullmatch(r"chrome-extension://[a-p]{32}", origin))

        def response(self, status, value):
            body = json.dumps(value, ensure_ascii=False).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            origin = self.headers.get("Origin")
            if origin and self.origin_allowed():
                self.send_header("Access-Control-Allow-Origin", origin)
                self.send_header("Vary", "Origin")
            self.end_headers()
            self.wfile.write(body)

        def do_OPTIONS(self):
            if not self.origin_allowed():
                self.response(403, {"ok": False, "error": "Only the local capture extension is allowed"})
                return
            self.send_response(204)
            if self.headers.get("Origin"):
                self.send_header("Access-Control-Allow-Origin", self.headers["Origin"])
            self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
            self.send_header("Access-Control-Allow-Headers", "Content-Type, X-Paper-Ingest-Token")
            self.send_header("Content-Length", "0")
            self.end_headers()

        def do_POST(self):
            if self.path != "/ingest":
                self.response(404, {"ok": False, "error": "Unknown route"})
                return
            if not self.origin_allowed() or not hmac.compare_digest(
                    self.headers.get("X-Paper-Ingest-Token", "").encode(), token.encode()):
                self.response(403, {"ok": False, "error": "Invalid local connection code or origin"})
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if not 0 < length <= MAX_REQUEST or self.headers.get_content_type() != "application/json":
                    raise ValueError("Expected a JSON capture of at most 64 MiB")
                self.connection.settimeout(8)
                body = self.rfile.read(length)
                if len(body) != length:
                    raise ValueError("Incomplete capture body")
                capture = json.loads(body)
                if not isinstance(capture, dict) or capture.get("format") != FORMAT:
                    raise ValueError("Unrecognized capture format")
                job = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:8]
                destination = output_root / job
                with tempfile.TemporaryDirectory(prefix=".bridge-source-", dir=output_root) as temporary:
                    source = Path(temporary) / "capture.json"
                    source.write_bytes(body)
                    result = convert_html(source, destination)
                    result["validation"] = verify_bundle(destination)
                self.response(200, result)
            except (OSError, ValueError, RuntimeError, socket.timeout) as error:
                self.response(400, {"ok": False, "error": str(error)})

    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    server.daemon_threads = True
    return server, token


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-root", required=True, type=Path)
    parser.add_argument("--port", default=8765, type=int)
    parser.add_argument("--pairing-file", type=Path,
                        default=Path(__file__).resolve().parents[1] / ".state/bridge-pairing.json")
    args = parser.parse_args()
    server, token = make_server(args.output_root, args.port)
    args.pairing_file.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    descriptor = os.open(args.pairing_file, os.O_CREAT | os.O_TRUNC | os.O_WRONLY, 0o600)
    with os.fdopen(descriptor, "w") as stream:
        json.dump({"url": "http://127.0.0.1:" + str(server.server_port), "token": token,
                   "pid": os.getpid()}, stream)
    os.chmod(args.pairing_file, 0o600)
    emit({"ok": True, "listening": "127.0.0.1:" + str(server.server_port),
          "pairing_file": str(args.pairing_file), "output_root": str(args.output_root.absolute())})
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    run_main(main)
