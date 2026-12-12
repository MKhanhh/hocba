"""Lịch ôn môn Tài chính bền vững & Ngân hàng 2 (12–17/12/2026) → work/data/schedule.json + tools/tcb/D.json.
Mỗi ngày 1 chương, khoảng 1 tiếng. Thi chiều Thứ 5, 17/12."""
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
PASS = lambda m: {"type": "pass", "title": "Làm 1 lượt cả 103 câu (Đề thi → 🔁 Làm lại câu sai hôm nay → Làm 1 lượt) · không chắc thì bấm 🎲 Chọn đại", "minutes": m}
P = {
"2026-12-12": ("1 tiếng · Chương 1 (36 câu, chia 2 nửa)", 60, [GUIDE, E(63, 22), E(64, 22), REDO(14)]),
"2026-12-13": ("1 tiếng · Chương 2 (35 câu, chia 2 nửa)", 60, [REC(10, "Nhắc lại câu Chương 1 đến hạn (đáp án đã đảo)"), E(65, 20), E(66, 20), REDO(10)]),
"2026-12-14": ("1 tiếng · Chương 3 (32 câu, chia 2 nửa)", 60, [REC(10, "Nhắc lại câu Chương 1–2 đến hạn (đáp án đã đảo)"), E(67, 20), E(68, 20), REDO(10)]),
"2026-12-15": ("1 tiếng · dò lại Chương 1 và 2", 60, [REC(10), RL(69, 22, "dò lại"), RL(70, 22, "dò lại"), REDO(6)]),
"2026-12-16": ("1 tiếng · dò lại Chương 3 + làm cả 103 câu", 60, [REC(5), RL(71, 20, "dò lại"), PASS(25), REDO(10)]),
"2026-12-17": ("Ngày thi (thi buổi chiều) · sáng ôn nhẹ 30 phút", 30, [REC(10, "Nhắc lại câu đến hạn, tối đa 10 phút (không học câu mới)"),
               {"type": "redo", "title": "🔥 Làm nhanh câu sai nhiều nhất (Đề thi → 🔁 Làm lại câu sai hôm nay → 🔥)", "minutes": 15},
               {"type": "exam_day", "title": "CHIỀU NAY THI. Ăn trưa đầy đủ, đến sớm. Làm câu dễ trước, không bỏ trống câu nào.", "minutes": 5}]),
}
NOTE = {"2026-12-12": "Chương 1", "2026-12-13": "Chương 2", "2026-12-14": "Chương 3", "2026-12-15": "Dò lại Ch1–2", "2026-12-16": "Dò lại Ch3 + cả 103 câu", "2026-12-17": "Thi (chiều)"}
out, D = [], []
d = date(2026, 12, 7)
while d <= date(2026, 12, 20):
    iso = d.isoformat()
    slot, bud, tasks = P.get(iso, ("Chưa có lịch" if iso < "2026-12-12" else "Sau ngày thi", 0, []))
    ts = [{**t, "id_n": 300 + i} for i, t in enumerate(tasks)]
    tot = sum(t["minutes"] for t in ts)
    if tot > bud: print("VƯỢT", iso, tot, bud)
    out.append({"date": iso, "wd": WD[d.weekday()], "label": f"{WDL[d.weekday()]}, {d.day}/{d.month}", "slot": slot, "budget": bud, "tasks": ts, "new_words": []})
    if ts: D.append([iso, bud, [[t["minutes"], "s" if t["type"] in ("recall", "redo", "pass") else ("d" if t["type"] == "exam" else "o"), t["title"]] for t in ts], NOTE.get(iso, "")])
    print(iso, WD[d.weekday()], bud, "tổng", tot)
    d += timedelta(days=1)
(W / "schedule.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
(H / "D.json").write_text(json.dumps(D, ensure_ascii=False))
