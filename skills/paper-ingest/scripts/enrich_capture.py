#!/usr/bin/env python3
"""Add locally available/public image bytes to a browser capture, on this Mac."""
import argparse
from pathlib import Path
import tempfile
import urllib.parse

from capture_html import collect_html, save_capture
from html_to_md import read_input
from io_contract import emit, run_main


def enrich_capture(source, output, *, fetch_images=False):
    capture, _ = read_input(source)
    with tempfile.TemporaryDirectory(prefix=".capture-images-", dir=Path(source).absolute().parent) as temporary:
        article = Path(temporary) / "article.html"
        article.write_text(capture["html"])
        collected = collect_html(article, base_url=capture.get("baseUrl", ""), fetch_images=fetch_images,
                                 supplied_assets=capture.get("assets", []))
    supplied = {asset["url"]: asset for asset in capture.get("assets", [])}
    for asset in collected["assets"]:
        supplied.setdefault(asset["url"], asset)
    capture["assets"] = list(supplied.values())
    supplied_urls = {urllib.parse.urljoin(capture.get("baseUrl", ""), url) for url in supplied}
    capture["warnings"] = capture.get("warnings", []) + [warning for warning in collected["warnings"]
        if urllib.parse.urljoin(capture.get("baseUrl", ""), warning["source"]) not in supplied_urls]
    return save_capture(capture, output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--fetch-images", action="store_true", help="Fetch public images locally, without exporting browser credentials")
    args = parser.parse_args()
    emit(enrich_capture(args.source, args.output, fetch_images=args.fetch_images))


if __name__ == "__main__":
    run_main(main)
