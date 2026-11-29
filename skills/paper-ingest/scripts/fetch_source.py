#!/usr/bin/env python3
"""Fetch one public source on this Mac; output a file and JSON metadata."""
import argparse
from pathlib import Path
import time
import urllib.error
import urllib.parse
import urllib.request

from io_contract import emit, run_main, write_json

MAX_SOURCE = 64 * 1024 * 1024


def fetch_bytes(url, *, timeout=15, limit=MAX_SOURCE, total_timeout=45):
    if urllib.parse.urlsplit(url).scheme not in ("http", "https"):
        raise ValueError("Only HTTP/HTTPS source URLs are accepted")
    if timeout <= 0 or total_timeout <= 0:
        raise ValueError("Download timeouts must be positive")
    deadline = time.monotonic() + total_timeout
    request = urllib.request.Request(url, headers={"User-Agent": "paper-ingest/1.0 (local document import)"})
    try:
        with urllib.request.urlopen(request, timeout=min(timeout, total_timeout)) as response:
            if int(response.headers.get("Content-Length", "0")) > limit:
                raise ValueError("Source exceeds download size limit")
            chunks, size = [], 0
            while True:
                if time.monotonic() >= deadline:
                    raise TimeoutError("Download exceeded its overall time budget")
                chunk = response.read1(min(65536, limit + 1 - size))
                if not chunk:
                    break
                chunks.append(chunk)
                size += len(chunk)
                if size > limit:
                    raise ValueError("Source exceeds download size limit")
            data = b"".join(chunks)
            metadata = {"url": response.url, "requested_url": url,
                        "mime_type": response.headers.get_content_type(),
                        "charset": response.headers.get_content_charset() or "utf-8",
                        "bytes": len(data)}
            return data, metadata
    except (urllib.error.URLError, TimeoutError) as error:
        raise RuntimeError("Download failed; use a browser capture for authenticated pages: " + str(error)) from error


def fetch_source(url, output, timeout=15):
    output = Path(output)
    if output.exists():
        raise FileExistsError("Source output already exists: " + str(output))
    data, metadata = fetch_bytes(url, timeout=timeout)
    if data.lstrip().startswith(b"%PDF-"):
        metadata["kind"] = "pdf"
    elif metadata["mime_type"] in ("text/html", "application/xhtml+xml") or b"<html" in data[:2048].lower():
        metadata["kind"] = "html"
    else:
        raise ValueError("Response is neither PDF nor HTML")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("xb") as stream:
        stream.write(data)
    write_json(str(output) + ".source.json", metadata)
    return {"ok": True, "path": str(output.absolute()), **metadata}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--timeout", type=float, default=15)
    args = parser.parse_args()
    emit(fetch_source(args.url, args.output, args.timeout))


if __name__ == "__main__":
    run_main(main)
