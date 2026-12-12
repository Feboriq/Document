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
    for filename, terms in {
        "privacy-policy.md": ["Privacy Policy", "FEBORIQ", "kjuns1@naver.com", "Delete", "Android"],
        "play-console.md": ["데이터 보안", "광고", "앱 액세스", "대상 연령", "콘텐츠 등급",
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
print("Validated four privacy notices and four Play Console worksheets.")
