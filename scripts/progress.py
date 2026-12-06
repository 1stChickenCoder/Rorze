#!/usr/bin/env python3
"""Tinh tien do tu cac checkbox trong weeks/ va checklists/, dem log ngay,
roi ghi bang tien do vao README.md (giua 2 dong danh dau PROGRESS).

Dung:  python scripts/progress.py
"""
import datetime as dt
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
START, END = "<!-- PROGRESS:START -->", "<!-- PROGRESS:END -->"
W1_START = dt.date(2026, 12, 7)
FIRST_DAY = W1_START
INTERVIEW = dt.date(2027, 4, 26)
BOX = re.compile(r"^\s*- \[( |x|X)\]", re.M)


def count(path: pathlib.Path) -> tuple[int, int]:
    marks = BOX.findall(path.read_text(encoding="utf-8"))
    return sum(m.lower() == "x" for m in marks), len(marks)


def bar(done: int, total: int, width: int = 20) -> str:
    pct = done / total if total else 0
    fill = round(pct * width)
    return f"`{'█' * fill}{'░' * (width - fill)}` {pct:5.1%}"


def log_dates() -> set[dt.date]:
    out = set()
    for p in (ROOT / "logs").rglob("*.md"):
        try:
            d = dt.date.fromisoformat(p.stem)
            if d >= FIRST_DAY:  # log khởi động trước 07/12 không tính
                out.add(d)
        except ValueError:
            pass
    return out


def streak(dates: set[dt.date], today: dt.date) -> int:
    d = today if today in dates else today - dt.timedelta(days=1)
    n = 0
    while d in dates:
        n += 1
        d -= dt.timedelta(days=1)
    return n


def main() -> None:
    today = dt.date.today()
    cur_week = 1 if today < W1_START else (today - W1_START).days // 7 + 1

    lines = [START, "", f"_Cập nhật tự động: {today:%d/%m/%Y}_", ""]
    dates = log_dates()
    elapsed = max(0, (min(today, INTERVIEW) - FIRST_DAY).days + 1)
    lines += [
        f"- 📅 Tuần hiện tại: **W{cur_week:02d}** · còn **{max(0, (INTERVIEW - today).days)}** ngày tới tuần phỏng vấn",
        f"- 📝 Số ngày có log: **{len(dates)}** / {elapsed} ngày đã qua · chuỗi hiện tại: **{streak(dates, today)}** ngày",
        "",
    ]

    td = tt = 0
    rows = ["| Tuần | Tiến độ | Xong |", "|---|---|---|"]
    for p in sorted((ROOT / "weeks").glob("W*.md")):
        d, t = count(p)
        td += d
        tt += t
        mark = " ◀ tuần này" if p.stem == f"W{cur_week:02d}" else ""
        rows.append(f"| [{p.stem}](weeks/{p.name}){mark} | {bar(d, t, 12)} | {d}/{t} |")
    lines += [f"**Tổng lộ trình:** {bar(td, tt)} ({td}/{tt} việc)", ""]

    lines += ["**Kỹ năng (checklists):**", "", "| Checklist | Tiến độ | Xong |", "|---|---|---|"]
    for p in sorted((ROOT / "checklists").glob("*.md")):
        d, t = count(p)
        lines.append(f"| [{p.stem}](checklists/{p.name}) | {bar(d, t, 12)} | {d}/{t} |")
    qd, qt = count(ROOT / "interview" / "question-bank.md")
    lines.append(f"| [question-bank](interview/question-bank.md) | {bar(qd, qt, 12)} | {qd}/{qt} |")
    lines += ["", "<details><summary>Chi tiết từng tuần</summary>", "", *rows, "", "</details>", "", END]

    text = README.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    text = pattern.sub(lambda _: "\n".join(lines), text)
    README.write_text(text, encoding="utf-8")
    print(f"Tổng: {td}/{tt} việc · log {len(dates)} ngày")


if __name__ == "__main__":
    main()
