"""Check the public notices and Play Console worksheets without network access."""
import json
import os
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
        "privacy-policy.md": ["Privacy Policy", "FEBORIQ", "kjuns1@naver.com", "Delete", "Android",
                              "(privacy-policy.ko.md)"],
        "privacy-policy.ko.md": ["개인정보처리방침", "FEBORIQ", "kjuns1@naver.com", "삭제",
                                 "(privacy-policy.md)", "만 13세 이상" if app == "autorun" else "어린이"],
        "declarations.md": ["IARC", "가족 정책", "심사용 영문 설명", "기기 또는 기타 ID",
                            "데이터 보안", "(play-console.md)", f"**선택** — {ages}."],
        "play-console.md": ["데이터 보안", "광고", "앱 액세스", "대상 연령", "콘텐츠 등급",
                            f"| 대상 연령 및 콘텐츠 | {ages} 선택.", "(declarations.md)",
                            f"https://github.com/Feboriq/Document/blob/main/{app}/privacy-policy.md",
                            "금융", "건강", "개인정보처리방침", "(privacy-policy.md)"],
    }.items():
        path = f"{app}/{filename}"
        require(f"]({path})" in index, f"Missing index link to {path}")
        require((root / path).resolve() == root / path, f"Unexpected link at {path}")
        body = (root / path).read_text(encoding="utf-8")
        for term in [*terms, f"com.feboriq.{app}"]:
            require(term in body, f"{path} missing {term}")
        for other in ("chess", "fivemok", "janggi", "autorun"):
            require(other == app or f"com.feboriq.{other}" not in body, f"Wrong package in {path}")
print("Validated bilingual privacy notices and submission guides for four apps.")
