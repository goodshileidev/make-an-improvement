import sys, json, glob, os
rows = json.load(open(sys.argv[1]))
valid = {(r["sheet"], r["row"]): r for r in rows if r["sheet"] in
         {"01_数据准备","02_模型开发","03_部署与编排","04_监控与安全","06_ML基础"}}
out = []
for f in sorted(glob.glob(os.path.join(os.path.dirname(sys.argv[1]), "map_*.json"))):
    data = json.load(open(f))
    out.extend(data["mappings"])
out.sort(key=lambda m: m["q"])
nums = [m["q"] for m in out]
assert len(nums) == len(set(nums)), "duplicate q"
missing = sorted(set(range(1, 271)) - set(nums))
if missing:
    print("MISSING", missing)
bad = [m for m in out if (m["sheet"], m["row"]) not in valid or valid[(m["sheet"], m["row"])]["title"] != m["title"]]
if bad:
    print("BAD IDS", bad[:10])
    sys.exit(1)
json.dump({"mappings": out}, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
print("merged", len(out), "missing", len(missing),
      "confidence", {c: sum(1 for m in out if m["confidence"] == c) for c in ("high", "medium", "low")})
