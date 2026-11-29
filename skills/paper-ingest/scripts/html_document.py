"""Local HTML DOM parsing and Markdown rendering. No network operations."""
import base64
import csv
from dataclasses import dataclass, field
import hashlib
import html
from html.parser import HTMLParser
import io
from pathlib import Path
import re
import urllib.parse
import xml.etree.ElementTree as ET

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "wbr"}
DROP = {"script", "style", "nav", "form", "button", "input", "iframe", "object", "embed", "noscript", "template"}
SVG_NAMES = {x.lower(): x for x in ("viewBox", "preserveAspectRatio", "linearGradient", "radialGradient",
             "clipPath", "clipPathUnits", "gradientUnits", "gradientTransform", "textLength", "lengthAdjust",
             "patternUnits", "patternContentUnits", "patternTransform", "markerWidth", "markerHeight", "refX", "refY", "foreignObject")}


@dataclass
class Node:
    tag: str
    attrs: dict = field(default_factory=dict)
    children: list = field(default_factory=list)

    def walk(self):
        yield self
        for child in self.children:
            if isinstance(child, Node):
                yield from child.walk()

    def text(self):
        return "".join(child.text() if isinstance(child, Node) else child for child in self.children)


class Parser(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.root = Node("document")
        self.stack = [self.root]
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        # Handle common omitted closing tags in otherwise valid article HTML.
        if tag in {"li", "p", "tr", "td", "th"} and self.stack[-1].tag == tag:
            self.stack.pop()
        node = Node(tag, dict(attrs))
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, 0, -1):
            if self.stack[index].tag == tag:
                del self.stack[index:]
                break

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def main_content(root):
    for tag in ("article", "main", "body"):
        candidates = [n for n in root.walk() if n.tag == tag]
        if candidates:
            return max(candidates, key=lambda n: len(n.text()))
    return root


def normalize_math(root):
    """Recover MathJax v2's DOM TeX without duplicating its rendered glyphs."""
    converted = 0
    for node in root.walk():
        if "display-formula" in node.attrs.get("class", "").split():
            sources = [c for c in node.children if isinstance(c, Node) and c.tag == "tex-math"]
            if sources and any(n.tag == "script" and n.attrs.get("type", "").startswith("math/tex")
                               for c in sources for n in c.walk()):
                node.children = sources
        scripts = [c for c in node.children if isinstance(c, Node) and c.tag == "script"
                   and c.attrs.get("type", "").startswith("math/tex")]
        if not scripts:
            continue
        node.children = [c for c in node.children if not isinstance(c, Node) or
                         not any(k.startswith("MathJax") for k in c.attrs.get("class", "").split())]
        for script in scripts:
            tex = script.text().strip()
            tex = re.sub(r"^\\begin\{(?:equation\*?|displaymath)\}(.*?)\\end\{(?:equation\*?|displaymath)\}$",
                         r"\1", tex, flags=re.S).strip()
            display = "block" if "mode=display" in script.attrs.get("type", "") else "inline"
            script.tag, script.attrs = "math", {"alttext": tex, "display": display,
                                               "xmlns": "http://www.w3.org/1998/Math/MathML"}
            script.children = [Node("mtext", {}, [tex])]
            converted += 1
    return converted


def image_source(node):
    return (node.attrs.get("data") if node.tag == "object" else
            node.attrs.get("src") or node.attrs.get("data-src")) or ""


def is_image(node):
    return node.tag == "img" or node.tag in {"object", "embed"} and node.attrs.get("type", "").startswith("image/")


def safe_link(value, base=""):
    if not value:
        return ""
    value = urllib.parse.urljoin(base, value)
    if urllib.parse.urlsplit(value).scheme not in ("", "http", "https", "mailto"):
        return ""
    return value.replace(" ", "%20").replace("(", "%28").replace(")", "%29")


def safe_css(value):
    if re.search(r"@import|expression\s*\(", value, re.I):
        return False
    return all(url.strip().strip("'\"").startswith("#") for url in
               re.findall(r"url\s*\(([^)]*)\)", value, re.I))


def sanitize_svg(data):
    """Keep SVG/XML case and namespaces, including scientific foreignObject text."""
    try:
        root = ET.fromstring(data)
    except ET.ParseError as error:
        raise ValueError("Invalid SVG XML") from error
    if root.tag.rsplit("}", 1)[-1] != "svg":
        raise ValueError("SVG has no root")
    for element in root.iter():
        for child in list(element):
            tag = child.tag.rsplit("}", 1)[-1].lower()
            if tag in DROP and tag != "style" or tag == "style" and not safe_css(child.text or ""):
                element.remove(child)
        for key, value in list(element.attrib.items()):
            local = key.rsplit("}", 1)[-1].lower()
            if (local.startswith("on") or local in {"srcdoc", "srcset", "formaction", "ping"} or
                local == "style" and not safe_css(value) or
                local in {"href", "src"} and not value.startswith(("#", "data:image/"))):
                del element.attrib[key]
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def serialize(node, *, svg=False):
    """Remove executable markup and external SVG references."""
    if isinstance(node, str):
        return html.escape(node, quote=False)
    if node.tag == "style" and svg:
        css = node.text()
        if not safe_css(css):
            return ""
        return "<style>" + html.escape(css, quote=False) + "</style>"
    if node.tag in DROP:
        return ""
    if node.tag == "document":
        return "".join(serialize(child, svg=svg) for child in node.children)
    svg = svg or node.tag == "svg"
    if node.tag == "foreignobject":
        for child in node.children:
            if isinstance(child, Node):
                child.attrs.setdefault("xmlns", "http://www.w3.org/1999/xhtml")
    tag = SVG_NAMES.get(node.tag, node.tag) if svg else node.tag
    attributes = []
    for key, value in node.attrs.items():
        if value is None or key.startswith("on") or key in {"srcdoc", "srcset", "formaction", "ping"}:
            continue
        if key == "style" and not safe_css(value):
            continue
        if key in {"href", "xlink:href", "src"}:
            if svg:
                if not value.startswith("#") and not value.startswith("data:image/"):
                    continue
            elif key == "href" and not safe_link(value):
                continue
            elif key == "src" and not value.startswith("assets/"):
                continue
        attributes.append(f' {SVG_NAMES.get(key, key) if svg else key}="{html.escape(value, quote=True)}"')
    opening = "<" + tag + "".join(attributes) + ">"
    if node.tag in VOID:
        return opening
    foreign_style = ""
    if node.tag == "svg" and any(n.tag == "foreignobject" for n in node.walk()):
        foreign_style = ("<style>foreignObject .ltx_foreignobject_container{display:block;font-family:serif;line-height:1.1}"
                         "foreignObject .ltx_font_bold{font-weight:bold}"
                         "foreignObject .ltx_font_medium{font-weight:normal}"
                         "foreignObject .ltx_inline-block{display:inline-block;max-width:100%}"
                         "foreignObject .ltx_p{display:block}</style>")
    return opening + foreign_style + "".join(serialize(child, svg=svg) for child in node.children) + "</" + tag + ">"


class Assets:
    def __init__(self, output, base, supplied=(), local_root=None):
        self.output, self.base = Path(output), base
        self.local_root = Path(local_root).resolve() if local_root else None
        self.supplied = {urllib.parse.urljoin(base, a["url"]): a.get("dataUrl", "") for a in supplied}
        self.files, self.missing = {}, []

    def store(self, data, suffix):
        digest = hashlib.sha256(data).hexdigest()[:16]
        relative = "assets/" + digest + suffix
        path = self.output / relative
        path.parent.mkdir(exist_ok=True)
        if not path.exists():
            path.write_bytes(data)
        self.files[relative] = {"path": relative, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
        return relative

    def store_image(self, data):
        if len(data) > 16 * 1024 * 1024:
            raise ValueError("Image exceeds size limit")
        if data.startswith(b"\x89PNG\r\n\x1a\n"):
            return self.store(data, ".png")
        if data.startswith(b"\xff\xd8\xff"):
            return self.store(data, ".jpg")
        if data.startswith((b"GIF87a", b"GIF89a")):
            return self.store(data, ".gif")
        if data.startswith(b"RIFF") and data[8:12] == b"WEBP":
            return self.store(data, ".webp")
        if b"<svg" in data[:1024]:
            return self.store(sanitize_svg(data), ".svg")
        raise ValueError("Unsupported or invalid image")

    def resolve(self, source):
        absolute = urllib.parse.urljoin(self.base, source)
        try:
            data_url = source if source.startswith("data:") else self.supplied.get(absolute)
            if data_url:
                if len(data_url) > 24 * 1024 * 1024:
                    raise ValueError("Encoded image exceeds size limit")
                match = re.fullmatch(r"data:image/[a-zA-Z0-9.+-]+;base64,(.*)", data_url, re.S)
                if not match:
                    raise ValueError("Capture image must be an image data URL")
                return self.store_image(base64.b64decode(match.group(1), validate=True))
            if self.local_root and urllib.parse.urlsplit(source).scheme == "":
                path = (self.local_root / urllib.parse.unquote(urllib.parse.urlsplit(source).path)).resolve()
                if path.is_relative_to(self.local_root) and path.is_file():
                    return self.store_image(path.read_bytes())
        except (ValueError, OSError) as error:
            self.missing.append({"source": source, "reason": str(error)})
            return ""
        self.missing.append({"source": source, "reason": "Image bytes were not supplied"})
        return ""


class Renderer:
    def __init__(self, assets):
        self.assets = assets
        self.tables = []
        self.footnotes = []
        self.math_count = 0
        self.warnings = []

    def children(self, node):
        return "".join(self.render(child) for child in node.children)

    def table(self, node):
        if "ltx_equation" in node.attrs.get("class", ""):
            return "\n\n" + "\n\n".join(self.render(n) for n in node.walk() if n.tag == "math") + "\n\n"
        rows = [n for n in node.walk() if n.tag == "tr"]
        grid, spans, occupied = [], False, {}
        for row_index, row in enumerate(rows):
            cells = [n for n in row.children if isinstance(n, Node) and n.tag in {"td", "th"}]
            column = 0
            for cell in cells:
                while (row_index, column) in occupied:
                    column += 1
                rowspan, colspan = int(cell.attrs.get("rowspan", 1)), int(cell.attrs.get("colspan", 1))
                if not 1 <= rowspan <= 500 or not 1 <= colspan <= 100:
                    raise ValueError("Invalid table span")
                spans |= rowspan != 1 or colspan != 1
                content = self.children(cell).strip()
                for dy in range(rowspan):
                    for dx in range(colspan):
                        occupied[row_index + dy, column + dx] = content if dy == dx == 0 else ""
                column += colspan
        if not occupied:
            return ""
        height = max(r for r, _ in occupied) + 1
        width = max(c for _, c in occupied) + 1
        if height * width > 100000:
            raise ValueError("Table exceeds cell limit")
        grid = [[occupied.get((r, c), "") for c in range(width)] for r in range(height)]
        number = len(self.tables) + 1
        directory = self.assets.output / "tables"
        directory.mkdir(exist_ok=True)
        basename = "table-" + str(number).zfill(3)
        with (directory / (basename + ".csv")).open("w", newline="") as stream:
            csv.writer(stream).writerows(grid)
        original = serialize(node)
        (directory / (basename + ".html")).write_text(original)
        self.tables.append({"rows": height, "columns": width, "spans": bool(spans),
                            "csv": "tables/" + basename + ".csv", "html": "tables/" + basename + ".html"})
        if spans:
            return "\n\n" + original + "\n\n"
        def markdown_row(cells):
            return "| " + " | ".join(x.replace("|", "\\|").replace("\n", "<br>") for x in cells) + " |"
        has_header = bool(rows) and any(isinstance(c, Node) and c.tag == "th" for c in rows[0].children)
        header = grid[0] if has_header else [""] * width
        data = grid[1:] if has_header else grid
        caption = next((n.text().strip() for n in node.children if isinstance(n, Node) and n.tag == "caption"), "")
        return "\n\n" + (caption + "\n\n" if caption else "") + "\n".join(
            [markdown_row(header), markdown_row(["---"] * width), *map(markdown_row, data)]) + "\n\n"

    def render(self, node):
        if isinstance(node, str):
            text = re.sub(r"\s+", " ", node)
            return re.sub(r"([\\`*_])", r"\\\1", html.escape(text, quote=False))
        tag = node.tag
        classes = set(node.attrs.get("class", "").split())
        if classes & {"ltx_note_mark", "ltx_tag_note"}:
            return ""
        if "ltx_note" in classes:
            content_node = next((n for n in node.walk() if "ltx_note_content" in n.attrs.get("class", "").split()), None)
            if content_node:
                for n in content_node.walk():
                    if set(n.attrs.get("class", "").split()) & {"ltx_note_mark", "ltx_tag_note"}:
                        n.children = []
                body = self.children(content_node).strip()
                key = str(len(self.footnotes) + 1)
                self.footnotes.append({"key": key, "markdown": body, "html": serialize(content_node)})
                node.tag, node.attrs, node.children = "a", {"href": "#note-" + key}, [Node("sup", {}, [key])]
                return "[^" + key + "]"
        if is_image(node) and tag != "img":
            node.attrs = {"src": image_source(node), "alt": node.attrs.get("alt", "Figure")}
            node.tag = tag = "img"
        if tag in DROP or "hidden" in node.attrs or node.attrs.get("aria-hidden") == "true":
            return ""
        if tag == "math":
            self.math_count += 1
            tex = node.attrs.get("alttext") or next((n.text() for n in node.walk()
                if n.tag == "annotation" and "tex" in n.attrs.get("encoding", "")), "")
            if not tex:
                self.warnings.append("MathML without TeX source; preserved in HTML")
                return serialize(node)
            return "\n\n$$\n" + tex.strip() + "\n$$\n\n" if node.attrs.get("display") == "block" else "$" + tex.strip() + "$"
        if tag == "svg":
            node.attrs.setdefault("xmlns", "http://www.w3.org/2000/svg")
            relative = self.assets.store(serialize(node, svg=True).encode(), ".svg")
            title = next((n.text() for n in node.children if isinstance(n, Node) and n.tag == "title"), "Figure")
            return "\n\n![" + title.replace("]", "\\]") + "](" + relative + ")\n\n"
        if tag == "img":
            relative = self.assets.resolve(image_source(node))
            if not relative:
                node.tag, node.children = "document", []
                return ""
            node.attrs = {"src": relative, "alt": node.attrs.get("alt", "Figure")}
            return "![" + node.attrs["alt"].replace("]", "\\]") + "](" + relative + ")"
        if tag == "table":
            return self.table(node)
        if tag == "pre":
            text = node.text().rstrip()
            fence = "`" * max(3, max((len(m.group(0)) + 1 for m in re.finditer(r"`+", text)), default=3))
            return "\n\n" + fence + "\n" + text + "\n" + fence + "\n\n"
        if tag in {"ul", "ol"}:
            items = [c for c in node.children if isinstance(c, Node) and c.tag == "li"]
            return "\n\n" + "\n".join((str(i + 1) + ". " if tag == "ol" else "- ") +
                self.children(item).strip().replace("\n", "\n  ") for i, item in enumerate(items)) + "\n\n"
        content = self.children(node)
        if re.fullmatch(r"h[1-6]", tag):
            return "\n\n" + "#" * int(tag[1]) + " " + content.strip() + "\n\n"
        if tag in {"p", "div", "section", "article", "main", "figure", "blockquote", "dl", "dt", "dd"}:
            return "\n\n" + content.strip() + "\n\n"
        if tag == "figcaption":
            return "\n\n" + content.strip() + "\n\n"
        if tag in {"strong", "b"}:
            return "**" + content + "**"
        if tag in {"em", "i"}:
            return "*" + content + "*"
        if tag == "code":
            fence = "``" if "`" in node.text() else "`"
            return fence + node.text() + fence
        if tag == "a":
            url = safe_link(node.attrs.get("href"), self.assets.base)
            if url and not node.attrs.get("href", "").startswith("#"):
                node.attrs["href"] = url
            return "[" + content + "](" + url + ")" if url else content
        if tag == "br":
            return "\n"
        if tag == "hr":
            return "\n\n---\n\n"
        if tag in {"sub", "sup"}:
            return "<" + tag + ">" + content + "</" + tag + ">"
        return content
