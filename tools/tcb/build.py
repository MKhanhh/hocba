"""Dựng 103 câu Tài chính bền vững & Ngân hàng 2 vào app (thay toàn bộ đề Anh văn).
Chạy: python3 tools/tcb/build.py   (đọc tools/tcb/questions.json + content1/2.py → work/data/...)"""
import json, re, sys, pathlib
H = pathlib.Path(__file__).parent; W = H.parent.parent / "work" / "data"
sys.path.insert(0, str(H))
from content1 import C1
from content2 import C2, C3
CT = {**C1, **C2, **C3}
Q = json.loads((H / "questions.json").read_text())
# 6 bài học (mỗi chương chia đôi) + 3 bài chương đầy đủ để dò lại nhanh
BAI = [(63, 1, 1, 18), (64, 1, 19, 36), (65, 2, 1, 18), (66, 2, 19, 35), (67, 3, 1, 16), (68, 3, 17, 32),
       (69, 1, 1, 36), (70, 2, 1, 35), (71, 3, 1, 32)]
FULL = {69, 70, 71}
NOTE = "Trắc nghiệm Tài chính bền vững và Ngân hàng 2 · đáp án theo chữ đỏ trong file của bạn."
def nz(s): return re.sub(r"[^a-z0-9%]", "", s.lower().replace("’", "'"))
bad = 0; meo = {}; index = []
for num, ch, a, b in BAI:
    qs = []
    for x in Q:
        c = int(x["ch"].split()[-1])
        if c != ch or not (a <= x["n"] <= b): continue
        key = f"{ch}.{x['n']}"
        spec, viq, ovi, tip = CT[key]
        chunks = []
        for part in spec.split(" | "):
            en, vi, r = [p.strip() for p in part.split(" = ")]
            chunks.append({"en": en, "vi": vi, "role": r})
        if nz(" ".join(c_["en"] for c_ in chunks)) != nz(x["text"]):
            bad += 1; print("LỆCH CỤM", key, "\n  gốc:", x["text"], "\n  cụm:", " ".join(c_["en"] for c_ in chunks))
        if len(ovi) != 4: bad += 1; print("THIẾU NGHĨA ĐÁP ÁN", key)
        ans = x["red"][0]; ai = "ABCD".index(ans)
        m = re.findall(r"chọn (?:câu (?:có|bắt đầu bằng) |cặp toàn chữ tốt: |đáp án cũng xấu: |câu không nói về nhà cung cấp: |câu dài nhất: |câu )?\*\*(.+?)\*\*", tip)
        if not m or nz(m[0].split("...")[0]) not in nz(x["opts"][ai]):
            bad += 1; print("MẸO KHÔNG KHỚP ĐÁP ÁN", key, m, "| đáp án:", x["opts"][ai])
        qs.append({"num": x["n"], "part": "fin", "part_label": "Trắc nghiệm", "bonus": False, "prompt": "",
                   "text": x["text"], "stem_en": x["text"], "options": x["opts"], "answer": ans,
                   "chunks": chunks, "vi_question": viq, "vi_full": f"{viq} → {ovi[ai]}", "options_vi": ovi,
                   "short": tip, "easy": tip, "super": "", "why_not": [], "tip": tip,
                   "read_aloud": x["opts"][ai], "g": "", "teacher": f"Chương {ch} · câu {x['n']}"})
        meo[f"de{num}#{x['n']}"] = tip
    name = f"📘 Chương {ch} đầy đủ · {len(qs)} câu (dò lại nhanh)" if num in FULL else f"Chương {ch} · câu {a}–{b}"
    ex = {"id": f"de{num}", "num": num, "name": name, "kind": "fin", "note": NOTE, "source": "builtin", "complete": True, "questions": qs}
    (W / "exams" / f"de{num}.json").write_text(json.dumps(ex, ensure_ascii=False, indent=1))
    index.append({"id": f"de{num}", "num": num, "name": name, "kind": "fin", "count": len(qs)})
    print(name, len(qs), "câu")
print("lỗi:", bad)
if bad: sys.exit(1)
(W / "exams" / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1))
(W / "meo.json").write_text(json.dumps(meo, ensure_ascii=False, indent=0))
(W / "azota_links.json").write_text("{}")
print("đã ghi index.json (", len(index), "bài ) · meo.json (", len(meo), "mẹo )")
