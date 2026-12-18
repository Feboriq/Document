"""Compile only reviewed public card fields, never a harness profile."""
from html import escape
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def validate(slug, card):
    if not re.fullmatch("[a-z][a-z0-9]{1,39}", slug) or slug in {"common", "public", "assets"}:
        raise ValueError(slug)
    keys = {"title", "kind", "summary", "label", "featured", "badge", "play"}
    if not isinstance(card, dict) or set(card) != keys:
        raise ValueError(f"{slug} card fields")
    for key, limit in (("title", 50), ("summary", 180), ("label", 32)):
        value = card[key]
        if (not isinstance(value, str) or not value.strip() or len(value) > limit
                or not value.isprintable() or re.search(r"[<>]|초안|미확정|확인 필요|TODO", value)):
            raise ValueError(f"{slug} {key}")
    if card["kind"] not in ("game", "utility") or card["badge"] not in ("", "new", "updated"):
        raise ValueError(f"{slug} category or badge")
    if type(card["featured"]) is not int or card["featured"] not in range(4):
        raise ValueError(f"{slug} featured")
    if card["play"] is not None and card["play"] != f"com.feboriq.{slug}":
        raise ValueError(f"{slug} Play package")
    return dict(id=slug, **card)


def catalog(root=ROOT):
    cards = []
    for file in sorted(root.glob("*/card.json")):
        if file.resolve() != file or not file.is_file():
            raise ValueError(file)
        cards.append(validate(file.parent.name, json.loads(file.read_text(encoding="utf-8"))))
    if sorted(c["featured"] for c in cards if c["featured"]) != [1, 2, 3]:
        raise ValueError("Choose one app per featured position 1–3")
    return cards


def directory(cards):
    rows = []
    for card in cards:
        slug = card["id"]
        rows.append(f'<article><img width="56" height="56" src="{slug}/icon.png" alt="">'
                    f'<div><h2><a href="{slug}/intro/">{escape(card["title"])}</a></h2>'
                    f'<a href="{slug}/policy/">개인정보처리방침</a> · '
                    f'<a href="{slug}/policy/terms/">이용약관</a></div></article>')
    template = (ROOT / "index.html").read_text()
    if template.count("<!-- directory -->") != 1:
        raise ValueError("Missing directory marker")
    return template.replace("<!-- directory -->", "\n".join(rows))


if __name__ == "__main__":
    cards = catalog()
    dest = ROOT / "public"
    if dest.resolve() != dest or not dest.is_dir():
        raise ValueError(dest)
    for name, content in (("apps.json", json.dumps(cards, ensure_ascii=False, indent=2)),
                          ("index.html", directory(cards))):
        with (dest / name).open("x", encoding="utf-8") as stream:
            stream.write(content)
    for card in cards:
        print(card["id"])
