#!/usr/bin/env python3
"""Package local HTML and available images as a reusable capture JSON."""
import argparse
import base64
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import json
import mimetypes
from pathlib import Path
from threading import Lock
import time
import urllib.parse

from fetch_source import fetch_bytes
from html_document import Parser, image_source, is_image, main_content, normalize_math
from io_contract import emit, run_main

FORMAT = "paper-ingest-capture-v1"


def collect_html(source, *, base_url="", fetch_images=False, timeout=8, supplied_assets=()):
    source = Path(source)
    if source.stat().st_size > 16 * 1024 * 1024:
        raise ValueError("HTML exceeds 16 MiB limit")
    original = source.read_text(encoding="utf-8")
    root = main_content(Parser(original).root)
    normalize_math(root)
    title = next((n.text().strip() for n in root.walk() if n.tag == "h1"), source.stem)
    images = list(dict.fromkeys(image_source(n) for n in root.walk() if is_image(n) and image_source(n)))
    if len(images) > 200:
        raise ValueError("Too many images; select the article body before capturing")
    local_root = source.parent.resolve()
    supplied = {urllib.parse.urljoin(base_url, asset["url"]): asset for asset in supplied_assets}
    deadline = time.monotonic() + 30
    budget_lock, collected_bytes = Lock(), 0

    def asset_result(url, data_url, size):
        nonlocal collected_bytes
        with budget_lock:
            if collected_bytes + size > 32 * 1024 * 1024:
                raise ValueError("Total image payload exceeds 32 MiB budget")
            collected_bytes += size
        return {"url": url, "dataUrl": data_url}, None

    def collect(reference):
        url = urllib.parse.urljoin(base_url, reference)
        try:
            if url in supplied:
                asset = supplied[url]
                return asset_result(asset["url"], asset["dataUrl"], len(asset["dataUrl"].encode()))
            if reference.startswith("data:image/"):
                return asset_result(reference, reference, len(reference.encode()))
            if not urllib.parse.urlsplit(reference).scheme:
                path = (local_root / urllib.parse.unquote(urllib.parse.urlsplit(reference).path)).resolve()
                if path.is_relative_to(local_root) and path.is_file():
                    if path.stat().st_size > 16 * 1024 * 1024:
                        raise ValueError("Image exceeds size limit")
                    data = path.read_bytes()
                    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
                    return asset_result(url, "data:" + mime + ";base64," + base64.b64encode(data).decode(), len(data))
            if fetch_images and urllib.parse.urlsplit(url).scheme in ("https", "http"):
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise TimeoutError("Image collection exceeded its 30 second time budget")
                with budget_lock:
                    if collected_bytes >= 32 * 1024 * 1024:
                        raise ValueError("Total image payload exceeds 32 MiB budget")
                data, metadata = fetch_bytes(url, timeout=min(timeout, remaining),
                                             total_timeout=remaining, limit=16 * 1024 * 1024)
                mime = metadata["mime_type"]
                if not mime.startswith("image/"):
                    raise ValueError("Image URL did not return an image")
                return asset_result(url, "data:" + mime + ";base64," + base64.b64encode(data).decode(), len(data))
            return None, {"source": reference, "reason": "Image was not available locally"}
        except (OSError, ValueError, RuntimeError) as error:
            return None, {"source": reference, "reason": str(error)}

    with ThreadPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(collect, images))
    return {"format": FORMAT, "url": base_url, "baseUrl": base_url, "title": title,
            "capturedAt": datetime.now(timezone.utc).isoformat(), "html": original,
            "assets": [asset for asset, _ in results if asset],
            "warnings": [warning for _, warning in results if warning]}


def save_capture(capture, output):
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    serialized = json.dumps(capture, ensure_ascii=False)
    if len(serialized.encode()) > 64 * 1024 * 1024:
        raise ValueError("Capture exceeds 64 MiB limit")
    with output.open("x") as stream:
        stream.write(serialized + "\n")
    return {"ok": True, "capture": str(output.absolute()), "assets": len(capture["assets"]),
            "omitted_images": len(capture["warnings"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--base-url", default="")
    parser.add_argument("--fetch-images", action="store_true", help="Fetch images on this Mac only; never on the GPU server")
    parser.add_argument("--timeout", default=8, type=float)
    args = parser.parse_args()
    emit(save_capture(collect_html(args.source, base_url=args.base_url,
                                  fetch_images=args.fetch_images, timeout=args.timeout), args.output))


if __name__ == "__main__":
    run_main(main)
