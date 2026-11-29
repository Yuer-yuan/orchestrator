#!/usr/bin/env python3
"""Compose source acquisition, local HTML/remote PDF conversion, and validation."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import urllib.parse

from capture_html import collect_html, save_capture
from fetch_source import fetch_source
from html_to_md import convert_html
from io_contract import emit, run_main, write_json
from verify_bundle import verify_bundle

PDF_HELPER = Path(__file__).resolve().parents[2] / "docling-converter/remote_convert.py"


def ingest(source, output, *, kind="auto", fetch_images=True, host="vlm-server",
           server_root="/home/guokc/mypro/gnn-mount-sda1/docling-paper", device="cuda:0", ocr="auto"):
    output = Path(output).expanduser().absolute()
    if output.exists():
        raise FileExistsError("Output already exists: " + str(output))
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".paper-source-", dir=output.parent) as temporary:
        work = Path(temporary)
        base_url = ""
        acquisition = {"path": str(Path(source).expanduser().absolute())}
        remote_source = urllib.parse.urlsplit(str(source)).scheme in ("http", "https")
        if remote_source:
            fetched = fetch_source(str(source), work / "source.bin")
            acquisition = {key: value for key, value in fetched.items() if key not in {"ok", "path"}}
            detected, base_url = fetched["kind"], fetched["url"]
            local = work / ("source.pdf" if detected == "pdf" else "source.html")
            (work / "source.bin").rename(local)
            if detected == "html" and fetched["charset"].lower().replace("-", "") != "utf8":
                local.write_text(local.read_bytes().decode(fetched["charset"]))
        else:
            local = Path(source).expanduser().resolve(strict=True)
            with local.open("rb") as stream:
                prefix = stream.read(2048).lstrip()
            detected = "pdf" if prefix.startswith(b"%PDF-") else "capture" if prefix.startswith(b"{") else "html"
        if kind != "auto" and kind != detected:
            raise ValueError("Requested source kind does not match its content: " + detected)
        if detected == "pdf":
            if local.suffix.lower() != ".pdf":
                shutil.copy2(local, work / "source.pdf")
                local = work / "source.pdf"
            command = [sys.executable, str(PDF_HELPER), str(local), "--output", str(output),
                       "--host", host, "--server-root", server_root, "--device", device, "--ocr", ocr]
            result = subprocess.run(command, stdout=sys.stderr)
            if result.returncode:
                raise RuntimeError("PDF conversion failed; its HDD job is retained by the remote helper")
        elif detected == "capture":
            convert_html(local, output)
        else:
            capture = collect_html(local, base_url=base_url, fetch_images=remote_source and fetch_images)
            capture_path = work / "capture.json"
            save_capture(capture, capture_path)
            convert_html(capture_path, output)
        validation = verify_bundle(output)
    receipt = {"ok": True, "kind": detected, "source": acquisition, "output": str(output),
               "markdown": str(output / "paper.md"), "validation": validation}
    write_json(output / "ingest.json", receipt)
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="Local PDF/HTML/capture JSON, or a public HTML/PDF URL")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--kind", choices=("auto", "pdf", "html", "capture"), default="auto")
    parser.add_argument("--skip-images", action="store_true", help="Skip fetching URL-based HTML images; captured/local images are kept")
    parser.add_argument("--host", default="vlm-server")
    parser.add_argument("--server-root", default="/home/guokc/mypro/gnn-mount-sda1/docling-paper")
    parser.add_argument("--device", default="cuda:0")
    parser.add_argument("--ocr", choices=("auto", "off", "force"), default="auto")
    args = parser.parse_args()
    emit(ingest(args.source, args.output, kind=args.kind, fetch_images=not args.skip_images,
                host=args.host, server_root=args.server_root, device=args.device, ocr=args.ocr))


if __name__ == "__main__":
    run_main(main)
