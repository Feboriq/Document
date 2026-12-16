"""Embed the app's Play PNG in standalone HTML, leaving gameplay images intact."""
import base64
from pathlib import Path
import re
import runpy

ROOT = Path(__file__).resolve().parents[1]
HEADER = re.compile(r'(<(?:div|span) class="(?:brand|banner)">|<header><b>)(<img [^>]+>)')
FAVICON = re.compile(r'<link rel="icon" [^>]+>')


def icon(app):
    path = ROOT / app / "icon.png"
    if path.resolve() != path or path.parent.parent != ROOT:
        raise ValueError(path)
    data = path.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n") or data[12:24] != b"IHDR" + (512).to_bytes(4, "big") * 2:
        raise ValueError(f"Expected a 512px PNG for {app}")
    return "data:image/png;base64," + base64.b64encode(data).decode("ascii")


def embed(app, page):
    uri = icon(app)
    link = f'<link rel="icon" type="image/png" href="{uri}">'
    if not FAVICON.search(page):
        page = page.replace("</head>", link + "\n</head>")
    else:
        page = FAVICON.sub(lambda _: link, page)
    return HEADER.sub(lambda m: m[1] + re.sub(r'src="[^"]*"', lambda _: f'src="{uri}"', m[2]), page)


def check(app, page, count):
    uri = icon(app)
    images = HEADER.findall(page)
    if (len(images) != count or any(f'src="{uri}"' not in img for _, img in images)
            or len(FAVICON.findall(page)) != 1 or embed(app, page) != page):
        raise ValueError(f"Check {app} header and tab icons")


if __name__ == "__main__":
    for name in runpy.run_path(str(ROOT / ".github/terms.py"))["THEMES"]:
        for section in ("intro", "policy"):
            file = ROOT / name / section / "index.html"
            if file.resolve() != file:
                raise ValueError(file)
            content = embed(name, file.read_text())
            check(name, content, 2 if section == "policy" and name != "slotdefense" else 1)
            file.write_text(content)
    runpy.run_path(str(ROOT / ".github/terms.py"), run_name="__main__")
