"""Embed the app's Play PNG in standalone HTML, leaving gameplay images intact."""
import base64
from html import escape
from pathlib import Path
import re
import runpy

ROOT = Path(__file__).resolve().parents[1]
HEADER = re.compile(r'(<(?:div|span) class="(?:brand|banner)">|<header><b>)(<img [^>]+>)[^<]*')
FAVICON = re.compile(r'<link rel="icon" [^>]+>')


def icon(app):
    path = ROOT / app / "icon.png"
    if path.resolve() != path or path.parent.parent != ROOT:
        raise ValueError(path)
    data = path.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n") or data[12:24] != b"IHDR" + (512).to_bytes(4, "big") * 2:
        raise ValueError(f"Expected a 512px PNG for {app}")
    return "data:image/png;base64," + base64.b64encode(data).decode("ascii")


NAMES = {"chess": "체스", "janggi": "장기", "fivemok": "5mok", "autorun": "AutoRun",
         "slotdefense": "텍스트 전선 2013"}
for item in runpy.run_path(str(ROOT / ".github/catalog.py"))["catalog"]():
    NAMES.setdefault(item["id"], escape(item["title"]))
CREDIT = re.compile(r'<!-- maker -->.*?<!-- /maker -->', re.S)


def maker():
    source = ROOT / "common/feboriq.png"
    if source.resolve() != source:
        raise ValueError(source)
    logo = base64.b64encode(source.read_bytes()).decode("ascii")
    return (
        '<!-- maker -->\n'
        '<div class="publisher" style="display:flex;justify-content:center;padding:20px 0 32px">'
        '<span style="display:inline-flex;align-items:center;gap:9px;border:1px solid #dce2ea;'
        'border-radius:24px;background:#fff;color:#12335b;padding:0 16px;'
        'font:600 13px/1.4 system-ui,sans-serif">'
        '<span style="color:#54637a">제작사</span>'
        f'<img alt="" width="46" height="46" style="image-rendering:auto" src="data:image/png;base64,{logo}">'
        '<b style="letter-spacing:.07em;color:#12335b;font:800 15px system-ui,sans-serif">FEBORIQ</b>'
        '</span></div>\n<!-- /maker -->'
    )


def embed(app, page):
    uri = icon(app)
    link = f'<link rel="icon" type="image/png" href="{uri}">'
    if not FAVICON.search(page):
        page = page.replace("</head>", link + "\n</head>")
    else:
        page = FAVICON.sub(lambda _: link, page)

    def header(match):
        image = re.sub(r'src="[^"]*"', lambda _: f'src="{uri}"', match[2])
        title = NAMES[app]
        if page.rfind('<article id="en"', 0, match.start()) > page.rfind('<article id="ko"', 0, match.start()):
            title = {"chess": "Chess", "janggi": "Janggi"}.get(app, title)
        return match[1] + image + title

    page = HEADER.sub(header, page)
    credit = maker()
    if CREDIT.search(page):
        return CREDIT.sub(lambda _: credit, page)
    return page.replace("</body>", credit + "\n</body>")


def check(app, page, count):
    uri = icon(app)
    images = HEADER.findall(page)
    if (len(images) != count or any(f'src="{uri}"' not in img for _, img in images)
            or len(FAVICON.findall(page)) != 1 or page.count(uri) != count + 1
            or page.count('class="publisher"') != 1 or CREDIT.findall(page) != [maker()]
            or embed(app, page) != page):
        raise ValueError(f"Check {app} header, tab and publisher images")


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
