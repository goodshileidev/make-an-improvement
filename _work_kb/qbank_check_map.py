"""校验匹配结果：每题恰好一条、目标知识点存在、置信度合法。

用法：python3 -I qbank_check_map.py <kp_candidates.tsv> <map.json> <起始题号> <结束题号>
map.json 格式：{"mappings": [{"q": 1, "sheet": "01_…", "row": 3, "confidence": "high"}, …]}
"""
import sys, json, csv

KP, MAP, LO, HI = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
valid = {}
with open(KP, encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        valid[(r["sheet"], int(r["row"]))] = r["concept"]
maps = json.load(open(MAP, encoding="utf-8"))["mappings"]
errs, seen = [], set()
for m in maps:
    key = (m.get("sheet"), m.get("row"))
    if key not in valid:
        errs.append(f"Q{m.get('q')}: unknown target {key}")
    if m.get("confidence") not in ("high", "medium", "low"):
        errs.append(f"Q{m.get('q')}: bad confidence {m.get('confidence')}")
    if m.get("q") in seen:
        errs.append(f"Q{m.get('q')}: duplicate")
    seen.add(m.get("q"))
missing = sorted(set(range(LO, HI + 1)) - seen)
extra = sorted(q for q in seen if not (LO <= q <= HI))
if missing:
    errs.append(f"missing {missing[:20]}")
if extra:
    errs.append(f"out of range {extra[:20]}")
conf = {c: sum(1 for m in maps if m.get("confidence") == c) for c in ("high", "medium", "low")}
print(f"{MAP}: {len(maps)} mappings, {conf}, errors={len(errs)}")
for e in errs[:20]:
    print("  E:", e)
sys.exit(1 if errs else 0)
