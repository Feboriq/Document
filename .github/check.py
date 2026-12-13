"""Check the public notices and Play Console worksheets without network access."""
import json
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

index = (root / "README.md").read_text()
for app in ("chess", "fivemok", "janggi", "autorun"):
    ages = "13~15세, 16~17세, 만 18세 이상"
    if app != "autorun":
        ages = "만 5세 이하, 6~8세, 9~12세, " + ages
    for filename, terms in {
        "terms-draft.md": ["효력 미발생", "(../../common/trader-status.md)"],
        "privacy-policy.md": ["Privacy Policy", "FEBORIQ", "kjuns1@naver.com", "Delete", "Android",
                              "(privacy-policy.ko.md)"],
        "privacy-policy.ko.md": ["개인정보처리방침", "FEBORIQ", "kjuns1@naver.com", "삭제",
                                 "(privacy-policy.md)", "만 13세 이상" if app == "autorun" else "어린이"],
        "declarations.md": ["IARC", "가족 정책", "심사용 영문 설명", "기기 또는 기타 ID",
                            "데이터 보안", "(play-console.md)", f"**선택** — {ages}."],
        "play-console.md": ["데이터 보안", "광고", "앱 액세스", "대상 연령", "콘텐츠 등급",
                            f"| 대상 연령 및 콘텐츠 | {ages} 선택.", "(declarations.md)",
                            f"https://feboriq.github.io/Document/{app}/policy/",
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
    for section in ("policy", "intro"):
        file = root / app / section / "index.html"
        require(file.resolve() == file and file.is_file(), str(file))
        page = file.read_text()
        require(f"https://feboriq.github.io/Document/{app}/{section}/" in index, str(file))
        require(not re.search(r"<(script|form|iframe|button|input|textarea)|contenteditable|\son\w+=", page, re.I), str(file))
        if section == "intro":
            require('href="../policy/index.html"' in page, str(file))
            continue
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
