#!/usr/bin/env python3
"""Tao file log cho hom nay (hoac ngay truyen vao) tu logs/TEMPLATE.md.

Dung:  python scripts/new_day.py            # hom nay
       python scripts/new_day.py 2026-12-07 # ngay cu the
"""
import datetime as dt
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
W0_START = dt.date(2026, 12, 3)
W1_START = dt.date(2026, 12, 7)
DOW = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]


def week_of(d: dt.date) -> int:
    if d < W1_START:
        return 0
    return (d - W1_START).days // 7 + 1


def main() -> None:
    d = dt.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else dt.date.today()
    path = ROOT / "logs" / f"{d:%Y}" / f"{d:%m}" / f"{d:%Y-%m-%d}.md"
    if path.exists():
        print(f"Da co: {path.relative_to(ROOT)}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    tpl = (ROOT / "logs" / "TEMPLATE.md").read_text(encoding="utf-8")
    text = (tpl.replace("{{DATE}}", d.isoformat())
               .replace("{{DOW}}", DOW[d.weekday()])
               .replace("{{WEEK}}", f"{week_of(d):02d}"))
    path.write_text(text, encoding="utf-8")
    print(f"Da tao: {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
