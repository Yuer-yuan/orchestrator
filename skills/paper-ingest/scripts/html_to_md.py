#!/usr/bin/env python3
"""Convert a local HTML/capture file to a self-contained reading bundle."""
import argparse
from datetime import datetime, timezone
import hashlib
import html
import json
from pathlib import Path
import re

from capture_html import FORMAT
from html_document import Assets, Parser, Renderer, main_content, normalize_math, serialize
from io_contract import emit, new_bundle, run_main, write_json

CSS = """body{font:17px/1.65 system-ui,sans-serif;max-width:960px;margin:40px auto;padding:0 24px;color:#202124}
img,svg{max-width:100%;height:auto}table{border-collapse:collapse;max-width:100%;margin:20px 0}
td,th{border:1px solid #ddd;padding:6px 10px}pre{overflow:auto;background:#f5f5f5;padding:16px}
figure{margin:24px 0}h1,h2,h3{line-height:1.3}math[display=block]{margin:16px 0}a{color:#1759ad}
article,main,section{columns:auto!important;column-count:1!important}"""


def read_input(path, base_url=""):
    path = Path(path)
    if path.stat().st_size > 64 * 1024 * 1024:
        raise ValueError("Input exceeds 64 MiB limit")
    source = path.read_text(encoding="utf-8")
    if source.lstrip().startswith("{"):
        capture = json.loads(source)
        if capture.get("format") != FORMAT or not isinstance(capture.get("html"), str):
            raise ValueError("Unrecognized capture JSON format")
        if (capture.get("htmlCharacters") is not None and len(capture["html"].encode("utf-16-le")) // 2 != capture["htmlCharacters"]
                or capture["html"].endswith("[Truncated]")):
            raise ValueError("Incomplete browser capture; use bounded article chunks")
        if not isinstance(capture.get("assets", []), list):
            raise ValueError("Capture assets must be a list")
        for asset in capture.get("assets", []):
            if not isinstance(asset, dict) or not isinstance(asset.get("url"), str) or not isinstance(asset.get("dataUrl"), str):
                raise ValueError("Invalid capture asset")
        capture.setdefault("baseUrl", capture.get("url", ""))
        if base_url:
            capture["baseUrl"] = base_url
        return capture, None
    return {"format": FORMAT, "html": source, "url": base_url, "baseUrl": base_url,
            "title": path.stem, "assets": [], "warnings": []}, path.parent


def convert_html(source, output, *, base_url="", minimum_text=100):
    capture, local_root = read_input(source, base_url)
    parsed = Parser(capture["html"]).root
    if any(n.tag in {"embed", "object", "iframe"} and
           ("application/pdf" in n.attrs.get("type", "") or ".pdf" in n.attrs.get("src", "").lower())
           for n in parsed.walk()):
        raise ValueError("This is a PDF viewer. Save its PDF locally and use the PDF route.")
    root = main_content(parsed)
    mathjax_formulas = normalize_math(root)
    with new_bundle(output) as staging:
        assets = Assets(staging, capture.get("baseUrl", ""), capture.get("assets", []), local_root)
        renderer = Renderer(assets)
        if mathjax_formulas:
            renderer.warnings.append("MathJax source exported as TeX; offline HTML shows the TeX source without a math renderer")
        markdown = renderer.render(root)
        if renderer.footnotes:
            markdown += "\n\n" + "\n\n".join("[^" + n["key"] + "]: " +
                n["markdown"].replace("\n", "\n    ") for n in renderer.footnotes)
        markdown = re.sub(r"\n[ \t]+\n", "\n\n", markdown)
        markdown = re.sub(r"\n{3,}", "\n\n", markdown).strip() + "\n"
        if len(markdown.strip()) < minimum_text:
            raise ValueError("Too little article content. Use a browser capture for rendered/authenticated pages.")
        title = next((n.text().strip() for n in root.walk() if n.tag == "h1"), capture.get("title", "Paper"))
        if not any(n.tag == "h1" for n in root.walk()):
            markdown = "# " + title + "\n\n" + markdown
        (staging / "paper.md").write_text(markdown)
        (staging / "source.html").write_text(capture["html"])
        notes_html = ("<section><h2>Notes</h2><ol>" + "".join(
            '<li id="note-' + n["key"] + '">' + n["html"] + '</li>' for n in renderer.footnotes) +
            "</ol></section>") if renderer.footnotes else ""
        clean = ('<!doctype html><html><head><meta charset="utf-8">'
                 '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; '
                 'img-src \'self\' data:; style-src \'unsafe-inline\'">'
                 '<meta name="viewport" content="width=device-width,initial-scale=1">'
                 '<title>' + html.escape(title) + '</title><style>' + CSS + '</style></head><body>' +
                 ('<h1>' + html.escape(title) + '</h1>' if not any(n.tag == "h1" for n in root.walk()) else '') +
                 serialize(root) + notes_html + '</body></html>')
        (staging / "paper.html").write_text(clean)
        report = {"ok": True, "kind": "html", "title": title, "source_url": capture.get("url", ""),
                  "processing": "local; no GPU, model, or network required for conversion",
                  "created_at": datetime.now(timezone.utc).isoformat(),
                  "source_sha256": hashlib.sha256(capture["html"].encode()).hexdigest(),
                  "markdown_characters": len(markdown), "math_expressions": renderer.math_count,
                  "footnotes": len(renderer.footnotes),
                  "assets": list(assets.files.values()), "tables": renderer.tables,
                  "omitted_images": assets.missing,
                  "warnings": capture.get("warnings", []) + renderer.warnings,
                  "files": {"markdown": "paper.md", "html": "paper.html", "source": "source.html"}}
        write_json(staging / "report.json", report)
    return {"ok": True, "output": str(Path(output).absolute()), "markdown": str(Path(output).absolute() / "paper.md"),
            "assets": len(report["assets"]), "tables": len(report["tables"]),
            "math_expressions": report["math_expressions"], "omitted_images": len(report["omitted_images"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--base-url", default="")
    args = parser.parse_args()
    emit(convert_html(args.source, args.output, base_url=args.base_url))


if __name__ == "__main__":
    run_main(main)
