import base64
import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from capture_html import FORMAT, collect_html
from html_to_md import convert_html
from paper_ingest import ingest
from verify_bundle import verify_bundle

SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 50"><script>alert(1)</script><style>text{fill:red}</style><foreignObject width="90" height="45"><p xmlns="http://www.w3.org/1999/xhtml">Case study text</p></foreignObject><path onclick="evil()" d="M0 0h10"/></svg>'


class HtmlImportTests(unittest.TestCase):
    def test_math_spans_svg_footnotes_and_missing_images(self):
        article = '''<nav>Do not include website navigation</nav><article><h1>Paper</h1>
<p>Equation <math alttext="a_b&lt;c"><mi>a</mi></math> and numeric results.</p>
<object type="image/svg+xml" data="plot.svg"></object><img src="missing.png" alt="MISSING IMAGE PLACEHOLDER">
<table><tr><th>Method</th><th>A</th><th>B</th></tr><tr><td rowspan="2">X</td><td>1.25</td><td>2</td></tr><tr><td>3</td><td>4</td></tr></table>
<p>Footnote<span class="ltx_note"><sup class="ltx_note_mark">1</sup><span class="ltx_note_content"><sup class="ltx_note_mark">1</sup><span class="ltx_tag_note">1</span>Unique note text.</span></span></p>
<script>evil()</script></article>'''
        capture = {"format": FORMAT, "html": article, "url": "https://example.org/paper/",
                   "assets": [{"url": "plot.svg", "dataUrl": "data:image/svg+xml;base64," + base64.b64encode(SVG.encode()).decode()}]}
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            source = base / "capture.json"
            source.write_text(json.dumps(capture))
            output = base / "reading"
            with patch("urllib.request.urlopen", side_effect=AssertionError("Conversion must be offline")):
                convert_html(source, output)
            markdown = (output / "paper.md").read_text()
            self.assertIn("$a_b<c$", markdown)
            self.assertIn('<td rowspan="2">X</td>', markdown)
            self.assertNotIn("MISSING IMAGE PLACEHOLDER", markdown)
            self.assertNotIn("website navigation", markdown)
            self.assertEqual(markdown.count("Unique note text."), 1)
            self.assertIn("[^1]: Unique note text.", markdown)
            with (output / "tables/table-001.csv").open() as stream:
                rows = list(csv.reader(stream))
            self.assertEqual(rows, [["Method", "A", "B"], ["X", "1.25", "2"], ["", "3", "4"]])
            asset = next((output / "assets").glob("*.svg")).read_text()
            self.assertIn('viewBox="0 0 100 50"', asset)
            self.assertIn("foreignObject", asset)
            self.assertIn("Case study text", asset)
            self.assertIn("fill:red", asset)
            self.assertNotIn("script", asset)
            self.assertNotIn("onclick", asset)
            self.assertNotIn("evil()", (output / "paper.html").read_text())
            self.assertEqual(verify_bundle(output)["local_images"], 1)
            with self.assertRaises(FileExistsError):
                convert_html(source, output)

    def test_collection_is_local_by_default_and_confines_file_reads(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            source = base / "article.html"
            source.write_text('<article><h1>Title</h1><object type="image/svg+xml" data="chart.svg"></object><img src="../outside.png"><p>' + "Article text. " * 30 + '</p></article>')
            (base / "chart.svg").write_text(SVG)
            with patch("urllib.request.urlopen", side_effect=AssertionError("No implicit network")):
                capture = collect_html(source)
                result = ingest(str(source), base / "result")
            self.assertEqual(len(capture["assets"]), 1)
            self.assertEqual(len(capture["warnings"]), 1)
            self.assertTrue(result["validation"]["ok"])

    def test_broken_image_link_is_detected(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            (base / "paper.md").write_text("# Paper\n\n![plot](assets/absent.png)\n")
            (base / "report.json").write_text('{"kind":"html"}')
            with self.assertRaisesRegex(ValueError, "Broken"):
                verify_bundle(base)

    def test_escaped_bracket_in_image_caption_is_still_checked(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            (base / "paper.md").write_text(r"![Figure with E[Nq\]](assets/absent.png)" + "\n")
            (base / "report.json").write_text('{"kind":"html"}')
            with self.assertRaisesRegex(ValueError, "Broken"):
                verify_bundle(base)
            (base / "assets").mkdir()
            (base / "assets/absent.png").write_bytes(b"fixture")
            self.assertEqual(verify_bundle(base)["local_images"], 1)

    def test_ieee_mathjax_source_is_preserved_without_rendered_duplicates(self):
        article = '''<article><h1>MathJax paper</h1><p>''' + "Article text. " * 15 + '''
<tex-math notation="LaTeX"><span class="MathJax">DUPLICATE GLYPHS</span><script type="math/tex">\\mu</script></tex-math></p>
<disp-formula class="display-formula"><tex-math><div class="MathJax_Display">DUPLICATE EQUATION</div><script type="math/tex; mode=display">\\begin{equation*}E[N]=\\frac{A}{k-A} \\tag{1}\\end{equation*}</script></tex-math><span class="formula">View Source<img src="ui-icon.gif"><span class="tex">DUPLICATE SOURCE</span></span></disp-formula></article>'''
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            source = base / "paper.html"
            source.write_text(article)
            result = convert_html(source, base / "reading")
            markdown = (base / "reading/paper.md").read_text()
            self.assertEqual(result["math_expressions"], 2)
            self.assertIn("$\\mu$", markdown)
            self.assertIn("E[N]=\\frac{A}{k-A} \\tag{1}", markdown)
            self.assertNotIn("DUPLICATE", markdown)
            self.assertNotIn("View Source", markdown)
            self.assertNotIn("begin{equation", markdown)
            self.assertEqual(result["omitted_images"], 0)

    def test_truncated_browser_capture_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            source = base / "capture.json"
            source.write_text(json.dumps({"format": FORMAT, "html": "<article>partial[Truncated]"}))
            with self.assertRaisesRegex(ValueError, "Incomplete"):
                convert_html(source, base / "reading")
            self.assertFalse((base / "reading").exists())

    def test_inline_svg_foreignobject_gets_html_namespace(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            source = base / "paper.html"
            source.write_text('<article><h1>Paper</h1><p>' + 'Article text. ' * 15 +
                              '</p><svg viewBox="0 0 300 100"><foreignObject width="300" height="100"><span class="ltx_font_bold">Case Study text</span></foreignObject></svg></article>')
            convert_html(source, base / "reading")
            asset = next((base / "reading/assets").glob('*.svg'))
            root = ET.fromstring(asset.read_bytes())
            label = root.find('.//{http://www.w3.org/1999/xhtml}span')
            self.assertIsNotNone(label)
            self.assertEqual(label.text, 'Case Study text')

    def test_pdf_route_calls_gpu_helper_with_hdd_workspace(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            source = base / "input.pdf"
            source.write_bytes(b"%PDF-1.7\nfixture")
            output = base / "reading"
            def helper(command, **kwargs):
                self.assertIn("--host", command)
                self.assertIn("vlm-server", command)
                self.assertIn("/home/guokc/mypro/gnn-mount-sda1/docling-paper", command)
                self.assertNotIn("--allow-downloads", command)
                output.mkdir()
                (output / "paper.md").write_text("# PDF paper\n\nValidated result.\n")
                (output / "report.json").write_text("{}")
                return subprocess.CompletedProcess(command, 0)
            with patch("paper_ingest.subprocess.run", side_effect=helper):
                self.assertEqual(ingest(str(source), output)["kind"], "pdf")


if __name__ == "__main__":
    unittest.main()
