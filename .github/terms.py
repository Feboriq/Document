"""Render the public terms from a deliberately small, escaped Markdown subset."""
from html import escape
from pathlib import Path
import re
import runpy

embed = runpy.run_path(str(Path(__file__).with_name("icons.py")))["embed"]

THEMES = {
    "chess": ("체스", "#244c4b", "#edf5f0"),
    "fivemok": ("5mok · 오목", "#794315", "#fff4df"),
    "janggi": ("장기", "#863531", "#fff3ea"),
    "autorun": ("AutoRun", "#1554a0", "#edf5ff"),
    "slotdefense": ("텍스트 전선 2013", "#61328a", "#f6f0ff"),
}
for item in runpy.run_path(str(Path(__file__).with_name("catalog.py")))["catalog"]():
    THEMES.setdefault(item["id"], (item["title"], "#08295b", "#edf2f8"))
BASE = "https://feboriq.github.io/document/"
EMAIL = "kjuns1@naver.com"
REFUND = "https://support.google.com/googleplay/answer/2479637?hl=ko"


def render(app, text):
    name, ink, tint = THEMES[app]
    title = name + " 이용약관"
    privacy = BASE + app + "/policy/"
    package = "com.feboriq." + app
    links = {"개인정보처리방침": privacy, EMAIL: "mailto:" + EMAIL,
             "Google Play 환불 안내": REFUND}
    for marker in (package, "시행일", "FEBORIQ", "일회성", "법정대리인", "청약철회", "이용 종료"):
        if marker not in text:
            raise ValueError(f"{app} terms missing {marker}")
    if re.search(r"초안|효력 미발생|검토용|미확정|TODO", text):
        raise ValueError(f"Unfinished terms for {app}")
    for label, url in links.items():
        if f"[{label}]({url})" not in text:
            raise ValueError(f"{app} terms missing {label}")

    def inline(s):
        s = escape(s)
        for label, url in links.items():
            s = s.replace(f"[{label}]({url})", f'<a href="{url}">{label}</a>')
        return re.sub(r"\*\*([^*\n]+)\*\*", r"<strong>\1</strong>", s)

    heading, meta, summary, *blocks = text.strip().split("\n\n")
    if heading != "# " + title or not re.fullmatch(
            rf"FEBORIQ · {re.escape(package)} · 시행일 \d{{4}}년 \d{{1,2}}월 \d{{1,2}}일", meta):
        raise ValueError(f"Check title and effective date for {app}")
    nav, body = [], []
    for block in blocks:
        if block.startswith("## "):
            i = len(nav) + 1
            label = escape(block[3:])
            nav.append(f'<a href="#t{i}">{label}</a>')
            body.append(f'<h2 id="t{i}">{label}</h2>')
        else:
            body.append(f"<p>{inline(block)}</p>")
    if len(nav) < 7:
        raise ValueError("Missing terms sections")
    return embed(app, f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · FEBORIQ</title>
<style>
:root{{--ink:{ink};--tint:{tint}}}
*{{box-sizing:border-box}}
body{{margin:0;background:#fcfcfa;color:#242931;font:1rem/1.8 system-ui,sans-serif;word-break:keep-all;overflow-wrap:anywhere}}
main{{max-width:49rem;margin:auto;padding:2rem clamp(1.2rem,4vw,2.5rem) 4rem}}
a{{color:var(--ink);text-underline-offset:.24em}}
a:focus-visible{{outline:3px solid currentColor;outline-offset:3px}}
header,footer{{display:flex;flex-wrap:wrap;justify-content:space-between;gap:.7rem;font-weight:650;color:var(--ink)}}
header{{border-top:5px solid;padding-top:1rem}}
header b{{letter-spacing:.16em;display:flex;align-items:center;gap:.65rem}}
header img{{border-radius:22%}}
header{{align-items:center}}
h1,h2{{line-height:1.35;letter-spacing:-.035em;text-wrap:balance}}
h1{{font-size:clamp(2rem,5vw,3rem);margin:2.6rem 0 .5rem}}
small{{color:#515769;font-size:.93rem}}
aside{{background:var(--tint);padding:1.25rem 1.5rem;border-left:4px solid var(--ink);margin:1.8rem 0}}
nav{{display:grid;grid-template-columns:1fr 1fr;gap:.5rem 1.2rem;font-size:.96rem}}
h2{{color:var(--ink);font-size:1.36rem;margin:2.3rem 0 1rem;padding-top:1.5rem;border-top:1px solid #d6d9dd;scroll-margin-top:1rem}}
p{{margin:.8rem 0}}
footer{{padding-top:1.4rem;border-top:1px solid var(--ink);margin-top:2.5rem}}
@media(max-width:36rem){{nav{{grid-template-columns:1fr}}}}
@media print{{nav,header,footer{{display:none}}h2{{break-after:avoid}}}}
</style>
</head>
<body><main id="top">
<header><b><img width="40" height="40" alt="" src="">FEBORIQ</b><a href="{BASE}{app}/intro/">{name} 소개</a></header>
<h1>{title}</h1>
<small>{escape(meta)}</small>
<aside>{inline(summary)}</aside>
<nav aria-label="약관 목차">{''.join(nav)}</nav>
<article>{chr(10).join(body)}</article>
<footer><a href="{privacy}">개인정보처리방침</a><a href="#top">처음으로 ↑</a></footer>
</main></body>
</html>
""")


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    for app in THEMES:
        folder = root / app / "policy"
        source = folder / "terms.md"
        target = folder / "terms/index.html"
        if source.resolve() != source or target.resolve() != target:
            raise SystemExit(f"Check path for {app}")
        page = render(app, source.read_text(encoding="utf-8"))
        target.parent.mkdir(exist_ok=True)
        target.write_text(page, encoding="utf-8")
