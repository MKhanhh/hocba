"""Lịch ôn môn Tài chính bền vững & Ngân hàng 2 (6–10/12/2026) → work/data/schedule.json + tools/tcb/D.json.
Mỗi ngày 1 chương, khoảng 1 tiếng. Thi Thứ 5, 10/12."""
import json, pathlib
from datetime import date, timedelta
H = pathlib.Path(__file__).parent; W = H.parent.parent / "work" / "data"
IDX = {x["num"]: x for x in json.loads((W / "exams" / "index.json").read_text())}
WD = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]
WDL = ["Thứ 2", "Thứ 3", "Thứ 4", "Thứ 5", "Thứ 6", "Thứ 7", "Chủ nhật"]
AIH = "làm theo 4 bước"
def E(n, m): return {"type": "exam", "ref": n, "mode": "new", "part": "1-50", "title": f"{IDX[n]['name']} ({AIH})", "minutes": m}
def RL(n, m, why="dò lại bài hôm trước"): return {"type": "relearn", "ref": n, "part": "1-50", "title": f"{why.capitalize()}: {IDX[n]['name']} · làm đến khi đúng 100% (đáp án đảo)", "minutes": m}
GUIDE = {"type": "self", "guide": True, "title": "Đọc 4 bước làm 1 câu trước khi học bài mới (1 phút)", "minutes": 2}
def REC(m, t="Nhắc lại câu đến hạn (đáp án đã đảo)"): return {"type": "recall", "title": t, "minutes": m}
REDO = lambda m: {"type": "redo", "title": "🔁 Làm lại câu sai + câu 🎲 chọn đại hôm nay (Đề thi → 🔁 Làm lại câu sai hôm nay, bấm từng bài)", "minutes": m}
PASS = lambda m: {"type": "pass", "title": "Làm 1 lượt cả 81 câu (Đề thi → 🔁 Làm lại câu sai hôm nay → Làm 1 lượt) · không chắc thì bấm 🎲 Chọn đại", "minutes": m}
P = {
"2026-12-06": ("1 tiếng · Chương 1 (36 câu)", 60, [GUIDE, E(63, 22), E(64, 22), REDO(14)]),
"2026-12-07": ("1 tiếng · Chương 2 (35 câu)", 60, [REC(10, "Nhắc lại câu Chương 1 đến hạn (đáp án đã đảo)"), E(65, 20), E(66, 20), REDO(10)]),
"2026-12-08": ("1 tiếng · Chương 3 (10 câu) + ôn Chương 1–2", 60, [REC(20, "Nhắc lại câu Chương 1–2 đến hạn (đáp án đã đảo)"), E(67, 15), RL(63, 8, "ôn lại"), RL(65, 8, "ôn lại"), REDO(9)]),
"2026-12-09": ("1 tiếng · ôn cả 81 câu", 60, [REC(10), PASS(30), REDO(20)]),
"2026-12-10": ("Ngày thi · chỉ ôn nhẹ", 30, [REC(10, "Nhắc lại câu đến hạn, tối đa 10 phút (không học câu mới)"),
               {"type": "redo", "title": "🔥 Làm nhanh câu sai nhiều nhất (Đề thi → 🔁 Làm lại câu sai hôm nay → 🔥)", "minutes": 15},
               {"type": "exam_day", "title": "HÔM NAY THI. Ăn uống đầy đủ, đến sớm. Làm câu dễ trước, không bỏ trống câu nào.", "minutes": 5}]),
}
NOTE = {"2026-12-06": "Chương 1", "2026-12-07": "Chương 2", "2026-12-08": "Chương 3 + ôn 1–2", "2026-12-09": "Ôn cả 81 câu", "2026-12-10": "Thi"}
out, D = [], []
d = date(2026, 11, 30)
while d <= date(2026, 12, 13):
    iso = d.isoformat()
    slot, bud, tasks = P.get(iso, ("Chưa có lịch" if iso < "2026-12-06" else "Sau ngày thi", 0, []))
    ts = [{**t, "id_n": 300 + i} for i, t in enumerate(tasks)]
    tot = sum(t["minutes"] for t in ts)
    if tot > bud: print("VƯỢT", iso, tot, bud)
    out.append({"date": iso, "wd": WD[d.weekday()], "label": f"{WDL[d.weekday()]}, {d.day}/{d.month}", "slot": slot, "budget": bud, "tasks": ts, "new_words": []})
    if ts: D.append([iso, bud, [[t["minutes"], "s" if t["type"] in ("recall", "redo", "pass") else ("d" if t["type"] == "exam" else "o"), t["title"]] for t in ts], NOTE.get(iso, "")])
    print(iso, WD[d.weekday()], bud, "tổng", tot)
    d += timedelta(days=1)
(W / "schedule.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
(H / "D.json").write_text(json.dumps(D, ensure_ascii=False))
