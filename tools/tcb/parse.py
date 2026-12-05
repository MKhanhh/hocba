import docx, re, json, sys
d = docx.Document(sys.argv[1])
qs, ch, cur = [], None, None
for p in d.paragraphs:
    t = p.text.strip()
    if not t: continue
    red = any(r.font.color is not None and r.font.color.rgb is not None and str(r.font.color.rgb) == "FF0000" and r.text.strip() for r in p.runs)
    if re.match(r"^CHƯƠNG\s+\d+", t, re.I): ch = t; continue
    m = re.match(r"^Câu\s*(\d+)\s*[.:]\s*(.*)", t)
    if m:
        cur = {"ch": ch, "n": int(m.group(1)), "text": m.group(2), "opts": [], "red": []}; qs.append(cur); continue
    m = re.match(r"^([A-D])\s*[.)]\s*(.*)", t)
    if m and cur is not None:
        cur["opts"].append(m.group(2))
        if red: cur["red"].append(m.group(1))
        continue
    if cur is not None and not cur["opts"]: cur["text"] += " " + t
    elif cur is not None: cur["opts"][-1] += " " + t
    else: print("NGOÀI:", t)
json.dump(qs, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
from collections import Counter
print(Counter(q["ch"] for q in qs))
for q in qs:
    if len(q["opts"]) != 4 or len(q["red"]) != 1: print("BẤT THƯỜNG", q["ch"], q["n"], len(q["opts"]), q["red"], q["text"][:60])
print("tổng", len(qs))
