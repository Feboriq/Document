import runpy
from pathlib import Path


def test():
    builder = runpy.run_path(str(Path(__file__).with_name("catalog.py")))
    cards = builder["catalog"]()
    base = dict(cards[0], title="다음 앱", featured=0, play=None)
    del base["id"]
    extra = builder["validate"]("nextapp", base)
    assert 'href="nextapp/policy/terms/"' in builder["directory"]([*cards, extra])
    for slug, change in (("../escape", {}), ("js-autorun", {}), ("example", {"play": "https://bad"}),
                         ("example", {"summary": "[확인 필요]"}),
                         ("example", {"token": "private"}), ("example", {"title": "<script>"})):
        try:
            builder["validate"](slug, {**base, **change})
        except ValueError:
            continue
        raise AssertionError(slug)


if __name__ == "__main__":
    test()
