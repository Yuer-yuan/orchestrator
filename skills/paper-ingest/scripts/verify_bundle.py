#!/usr/bin/env python3
"""Read and validate a Markdown reading bundle without changing it."""
import argparse
import json
from pathlib import Path
import re
import urllib.parse

from io_contract import emit, run_main


def verify_bundle(directory):
    directory = Path(directory).resolve()
    for name in ("paper.md", "report.json"):
        if not (directory / name).is_file():
            raise ValueError("Missing required bundle file: " + name)
    markdown = (directory / "paper.md").read_text()
    if not markdown.strip():
        raise ValueError("Markdown is empty")
    report = json.loads((directory / "report.json").read_text())
    refs = re.findall(r"!\[(?:\\.|[^\\\]])*\]\(([^\n)]+)\)", markdown)
    refs += re.findall(r'<img\b[^>]*\bsrc=[\"\']([^\"\']+)', markdown, re.I)
    images, remote = set(), set()
    for reference in refs:
        reference = reference.strip().strip("<>")
        if urllib.parse.urlsplit(reference).scheme in {"http", "https", "data"}:
            remote.add(reference)
            continue
        path = (directory / urllib.parse.unquote(reference)).resolve()
        if not path.is_relative_to(directory) or not path.is_file():
            raise ValueError("Broken or external local image link: " + reference)
        images.add(reference)
    if report.get("kind") == "html" and remote:
        raise ValueError("HTML reading bundle contains images that are not local")
    return {"ok": True, "bundle": str(directory), "markdown_characters": len(markdown),
            "local_images": len(images), "remote_images": len(remote),
            "report": str(directory / "report.json")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    emit(verify_bundle(args.directory))


if __name__ == "__main__":
    run_main(main)
