"""Check the public notices and Play Console worksheets without network access."""
import json
import runpy
import os
import re
import html
from pathlib import Path

root = Path(__file__).resolve().parents[1]
policy = json.loads((root / ".github/codex-governance.json").read_text())


def require(condition, message):
    if not condition:
        raise SystemExit(message)


require(policy["schemaVersion"] == 2 and policy["requiredChecks"] == ["Policy documents"]
        and policy["reviewerLogin"] == "junsung-bot[bot]"
        and policy["prAuthorLogin"] == policy["assigneeLogin"] == "JunSungKang"
        and policy["mergeMethods"] == {"main": "squash"}, "Unexpected governance settings")
if os.environ.get("GITHUB_EVENT_NAME") == "pull_request":
    pr = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())["pull_request"]
    require(pr["user"]["login"] == policy["prAuthorLogin"], "Unexpected PR author")

# GitHub Pages paths are case-sensitive, even on a case-insensitive checkout.
pages_path = re.compile(r"feboriq\.github\.io/(document)(?=/|[?#)|\s]|$)", re.I)
for pattern in ("*.md", "*.html"):
    for source in root.rglob(pattern):
        if ".git" in source.relative_to(root).parts:
            continue
        require(source.resolve() == source, f"Unexpected link at {source}")
        for match in pages_path.finditer(source.read_text(encoding="utf-8")):
            require(match[1] == "document", f"Use lowercase /document/ in {source}")

index = (root / "README.md").read_text()
pages = (root / ".github/workflows/pages.yml").read_text()
apps = {path.parent.name for path in root.glob("*/policy") if path.is_dir()}
builder = runpy.run_path(str(root / ".github/catalog.py"))
cards = builder["catalog"]()
require({c["id"] for c in cards} == apps, "Every published policy requires a reviewed card and vice versa")
home = builder["directory"](cards)
runpy.run_path(str(root / ".github/test_catalog.py"))["test"]()
require("(https://feboriq.github.io/document/)" in index, "Missing brand homepage")
require("for file in common/flame.png common/feboriq.png; do" in pages
        and 'install -Dm644 "$app/icon.png" "public/$app/icon.png"' in pages, "Check home assets in Pages")
require("페보리큐" in home and "mailto:kjuns1@naver.com" in home, "Check brand and contact")
require(not re.search(r"<(script|iframe|form)|\son\w+=", home, re.I), "Keep the homepage static")
for target in re.findall(r'(?:href|src)="([^"]+)"', home):
    if target.startswith("#"):
        require(f'id="{target[1:]}"' in home, f"Missing section {target}")
    elif target not in ("https://feboriq.github.io/", "https://feboriq.github.io/apps/", "https://feboriq.github.io/#story") and not target.startswith("mailto:"):
        dest = root / target
        if target.endswith("/"):
            dest = dest / "index.html"
        require(dest.is_relative_to(root) and dest.resolve() == dest and dest.is_file(), f"Check {target}")
for app in apps:
    for target in ("icon.png", "intro/", "policy/", "policy/terms/"):
        require(f'"{app}/{target}"' in home, f"Missing homepage link for {app}/{target}")
print(f"Validated brand homepage and links for {len(apps)} apps.")
terms = runpy.run_path(str(root / ".github/terms.py"))
icons = runpy.run_path(str(root / ".github/icons.py"))
require(apps == set(terms["THEMES"]), "Check the app list for terms")
trader = (root / "common/trader-status.md").read_text()
for app in sorted(apps):
    require(f'src="{app}/icon.png"' in index, f"Check README icon for {app}")
    # In the Android workspace, compare against the source as well as the embedded copies.
    play_icon = root.parent / "apps" / app / "play/icon-512.png"
    if play_icon.is_file():
        require(play_icon.resolve() == play_icon and (root / app / "icon.png").resolve() == root / app / "icon.png"
                and play_icon.read_bytes() == (root / app / "icon.png").read_bytes(),
                f"Refresh {app}/icon.png from the current Play icon and rerun .github/icons.py")
    for section in ("intro", "policy", "policy/terms"):
        page = root / app / section / "index.html"
        require(page.resolve() == page, f"Unexpected path for {page}")
        icons["check"](app, page.read_text(), 2 if section == "policy" and app != "slotdefense" else 1)
    md = root / app / "policy/terms.md"
    public = root / app / "policy/terms/index.html"
    url = f"https://feboriq.github.io/document/{app}/policy/terms/"
    require(not (md.parent / "terms-draft.md").exists(), f"Obsolete draft in {app}")
    require(md.resolve() == md and public.resolve() == public, f"Unexpected terms path in {app}")
    require(public.read_bytes() == terms["render"](app, md.read_text()).encode(), f"Run python3 -I .github/terms.py for {app}")
    require(f"({app}/policy/terms.md)" in index, f"Check terms source link for {app}")
    for source in (index, trader, (md.parent / "play-console.md").read_text(), (root / app / "intro/index.html").read_text()):
        require(url in source and "terms-draft.md" not in source, f"Check terms links for {app}")
    for section in ("policy", "intro"):
        file = root / app / section / "index.html"
        require(file.resolve() == file and file.is_file(), str(file))
        page = file.read_text()
        require(f"](https://feboriq.github.io/document/{app}/{section}/)" in index,
                f"Missing public link for {file}")
        require(not re.search(r"<(script|form|iframe|button|input|textarea)|contenteditable|\son\w+=", page, re.I), str(file))
        if section == "intro":
            require('href="../policy/index.html"' in page, str(file))
            require("<h1" in page and "<title>" in page, f"Missing intro title for {app}")

require("python3 -I .github/catalog.py > approved-apps.txt" in pages
        and "done < approved-apps.txt" in pages, "Use reviewed catalog for publication")
require("for section in intro policy policy/terms; do" in pages, "Publish intro, policy and terms")
print(f"Validated intro, policy and terms pages for {len(apps)} apps.")

for app in ("chess", "fivemok", "janggi", "autorun"):
    ages = "13~15세, 16~17세, 만 18세 이상"
    if app != "autorun":
        ages = "만 5세 이하, 6~8세, 9~12세, " + ages
    for filename, terms in {
        "privacy-policy.md": ["Privacy Policy", "FEBORIQ", "kjuns1@naver.com", "Delete", "Android",
                              "(privacy-policy.ko.md)"],
        "privacy-policy.ko.md": ["개인정보처리방침", "FEBORIQ", "kjuns1@naver.com", "삭제",
                                 "(privacy-policy.md)", "만 13세 이상" if app == "autorun" else "어린이"],
        "declarations.md": ["IARC", "가족 정책", "심사용 영문 설명", "기기 또는 기타 ID",
                            "데이터 보안", "(play-console.md)", f"**선택** — {ages}."],
        "play-console.md": ["데이터 보안", "광고", "앱 액세스", "대상 연령", "콘텐츠 등급",
                            f"| 대상 연령 및 콘텐츠 | {ages} 선택.", "(declarations.md)",
                            f"https://feboriq.github.io/document/{app}/policy/",
                            "금융", "건강", "개인정보처리방침", "(privacy-policy.md)"],
    }.items():
        path = f"{app}/policy/{filename}"
        require(f"]({path})" in index, f"Missing index link to {path}")
        require((root / path).resolve() == root / path, f"Unexpected link at {path}")
        body = (root / path).read_text(encoding="utf-8")
        for term in [*terms, f"com.feboriq.{app}"]:
            require(term in body, f"{path} missing {term}")
        for other in ("chess", "fivemok", "janggi", "autorun"):
            require(other == app or f"com.feboriq.{other}" not in body, f"Wrong package in {path}")
        if filename == "play-console.md":
            require(re.search(r"SHA-256은 \x60[0-9a-f]{64}\x60", body), path)
    file = root / app / "policy/index.html"
    page = file.read_text()
    for lang, suffix in (("ko", ".ko"), ("en", "")):
        md = (file.parent / f"privacy-policy{suffix}.md").read_text()
        md = re.sub(r"(?m)^\[.*?\]\(privacy-policy.*?\)$|^\| --- .*?$|^(?:#+ |\d+\. |- )", "", md)
        md = re.sub(r"\[(.*?)\]\(mailto:.*?\)", r"\1", md)
        md = md.replace("**", "").replace(chr(96), "").replace("|", "")
        block = page.split(f'<article id="{lang}"')[1].split("</header>")[1].split("</article>")[0]
        plain = html.unescape(re.sub("<[^>]*>", "", block))
        require("".join(plain.split()) == "".join(md.split()), f"{file} differs from {lang} source")
for doc in ("common/trader-status.md", "autorun/policy/consent.md"):
    require(doc in index and (root / doc).is_file(), doc)
print("Validated bilingual privacy notices and submission guides for four apps.")

# The legacy app has a separate package and separate Play declarations.
legacy = root / "js-autorun"
package = "jskang.jun.js_autorun"
for item, marker in {
    "privacy-policy": "https://feboriq.github.io/document/js-autorun",
    "target-audience": "만 5세 이하, 6~8세, 9~12세, 13~15세, 16~17세, 만 18세 이상",
    "data-safety": "수집하거나 공유하나요? | **아니요**",
    "financial-features": "앱에서 금융 기능을 제공하지 않음",
    "app-trader-status": "비판매자(Non-trader)",
}.items():
    doc = legacy / f"{item}.md"
    body = doc.read_text()
    require(f"(js-autorun/{doc.name})" in index, f"Missing link to {doc.name}")
    require(all(s in body for s in (package, "어플 자동실행(JS_AutoRun)", marker)), doc.name)
    require("com.feboriq.autorun" not in body, f"Wrong app in {doc.name}")

require("install -Dm644 js-autorun/index.html public/js-autorun/index.html" in {line.strip() for line in pages.splitlines()},
        "Unexpected JS_AutoRun public path")
notice = (legacy / "index.html").read_text()
require(not re.search(r"<(script|form|iframe|input|button)|contenteditable|\son\w+=", notice, re.I), "Active content")
source = (legacy / "privacy-policy.md").read_text().split("\n---\n")[0]
visible = notice.split("<main>")[1].split("</main>")[0]
require(html.unescape(re.sub("<[^>]*>", "", visible)).split() ==
        re.sub(r"^#+ ", "", source, flags=re.M).split(), "JS_AutoRun notice differs from source")
print("Validated five JS_AutoRun declarations and the public notice.")

# Check the five target audience groups declared for Text Front.
front_ages = "만 6세 이상 대상. **선택** — 6~8세, 9~12세, 13~15세, 16~17세, 만 18세 이상."
game = root / "slotdefense/policy"
for name, terms in {
    "privacy-policy.ko.md": ["개인정보처리방침", "구매 토큰", "급수", "삭제", "kjuns1@naver.com"],
    "privacy-policy.md": ["Privacy Policy", "purchase tokens", "rank", "deletion", "kjuns1@naver.com"],
    "play-console.md": [front_ages, "데이터 보안", "판매자", "금융", "대상 연령", "인앱 구매", "건강", "앱 액세스"],
    "declarations.md": [front_ages, "IARC", "가족 정책", "구매 내역", "금융", "판매자", "심사용 영문 설명"],
}.items():
    f = game / name
    body = f.read_text()
    require(f.resolve() == f and f"(slotdefense/policy/{name})" in index, f"Check link to {name}")
    for term in ["com.feboriq.slotdefense", "Google Play", *terms]:
        require(term in body, f"{name} missing {term}")
    if name == "play-console.md":
        require(re.search(r"SHA-256은 `(검증 대기|[a-f0-9]{64})`", body), "Check slotdefense candidate")
        require("https://feboriq.github.io/document/slotdefense/policy/" in body, "Check policy URL")
notice = (game / "index.html").read_text()
require(not re.search(r"<(script|form|iframe|input|button)|contenteditable|\son\w+=", notice, re.I), "Active content")
for lang, suffix in (("ko", ".ko"), ("en", "")):
    md = (game / f"privacy-policy{suffix}.md").read_text()
    md = re.sub(r"(?m)^\[.*?\]\(privacy-policy.*?\)$|^#+ ", "", md)
    md = re.sub(r"\[(.*?)\]\(mailto:.*?\)", r"\1", md).replace("`", "")
    block = notice.split(f'<article id="{lang}"')[1].split("</header>")[1].split("</article>")[0]
    require(html.unescape(re.sub("<[^>]*>", "", block)).split() == md.split(), f"slotdefense {lang} drift")
print("Validated slotdefense policy notices and billing disclosures.")
