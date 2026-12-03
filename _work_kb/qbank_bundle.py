"""合并题目（英/中）与匹配结果，生成拆分脚本使用的 qbank_bundle.json。

用法：python3 -I qbank_bundle.py <spec.json> <work目录> <来源说明>
work 目录需含：questions_en.json、questions_cn.json（可缺）、map_*.json
输出：<work>/qbank_bundle.json
"""
import sys, json, os, glob

SPEC, WORK, SOURCE = sys.argv[1], sys.argv[2], sys.argv[3]
spec = json.load(open(SPEC, encoding="utf-8"))
en = {q["number"]: q for q in json.load(open(os.path.join(WORK, "questions_en.json"), encoding="utf-8"))}
cn_path = os.path.join(WORK, "questions_cn.json")
cn = {q["number"]: q for q in json.load(open(cn_path, encoding="utf-8"))} if os.path.exists(cn_path) else {}

maps = []
for p in sorted(glob.glob(os.path.join(WORK, "map_*.json"))):
    if os.path.basename(p).startswith("map_c02"):  # 补充题库的匹配单独处理，题号会与主题库重叠
        continue
    maps += json.load(open(p, encoding="utf-8"))["mappings"]
by_q = {m["q"]: m for m in maps}
missing = sorted(set(en) - set(by_q))
if missing:
    sys.exit(f"未匹配的题号：{missing[:30]}")

concepts = {(ks["sheet"], i): r["concept"]
            for ks in spec["knowledge_sheets"] for i, r in enumerate(ks["rows"], 1)}


def qtext(q):
    if not q:
        return ""
    body = q["question"]
    if q.get("tag"):
        body = f"[{q['tag'].title()}]\n" + body
    if q["options"]:
        body += "\n\n" + "\n".join(q["options"])
    return body


def qtype(q):
    if q.get("tag"):
        return q["tag"].title()
    return "多选" if len(q["answer"]) > 1 else "单选"


# ---- 可选：SAP-C02 等补充题库（c02_*.json）：重复题只附社区投票，新增题单独成题 ----
def jload(name):
    path = os.path.join(WORK, name)
    return json.load(open(path, encoding="utf-8")) if os.path.exists(path) else None


c02_en = {q["number"]: q for q in (jload("c02_questions_en.json") or [])}
c02_cn = {q["number"]: q for q in (jload("c02_questions_cn.json") or [])}
c02_ov = jload("c02_overlap.json") or {"overlap": {}, "unique": []}
c02_map = {m["q"]: m for m in (jload("map_c02_unique.json") or {"mappings": []})["mappings"]}
refs = {}  # C03 题号 -> [C02 题号]
for k, v in c02_ov["overlap"].items():
    refs.setdefault(v["c03"], []).append(int(k))


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qbank_answer import pick_answer, top_vote  # noqa: E402


def votes_text(q):
    return "、".join(f"{v['answer']} {v['pct']}%" for v in sorted(q["votes"], key=lambda v: -v["pct"]))


items, index = {}, []
for n in sorted(en):
    q, c, m = en[n], cn.get(n), by_q[n]
    key = (m["sheet"], int(m["row"]))
    if key not in concepts:
        sys.exit(f"Q{n} 匹配到不存在的知识点 {key}")
    exp = q["explanation"] or ""
    if c and c.get("explanation"):
        exp = (exp + "\n\n— 中文解析 —\n" if exp else "") + c["explanation"]
    rec = {
        "number": n, "type": qtype(q),
        "answer": q["answer"] or "见解析",
        "en": qtext(q),
        "cn": qtext(c) if c else "（中文题库缺此题）",
        "explanation": exp or "（原题未提供解析）",
        "confidence": m["confidence"], "gap": m.get("gap", ""),
        "sheet": m["sheet"], "row": int(m["row"]), "concept": concepts[key],
        "stem_en": q["question"], "stem_cn": c["question"] if c else "",
        "label": f"Q{n}", "source": "main", "dispute": False,
    }
    for r2 in sorted(refs.get(n, [])):
        q2 = c02_en[r2]
        tv = top_vote(q2)
        line = f"SAP-C02 题库第 {r2} 题与本题相同" + (f"；社区投票：{votes_text(q2)}" if tv else "")
        alt, basis = pick_answer(q2)
        if tv and q["answer"] and alt != q["answer"]:
            rec["dispute"] = True
            line += f"。⚠ 社区投票多数为 {alt}，与本题答案 {q['answer']} 不同，请结合解析判断。"
        rec["explanation"] += "\n\n— " + line
        rec.setdefault("c02", []).append(r2)
    if rec.get("c02"):
        rec["type"] += f"\n≈C02 #{'/'.join(map(str, rec['c02']))}" + ("\n⚠争议" if rec["dispute"] else "")
    items.setdefault(m["sheet"], {}).setdefault(str(key[1]), []).append(rec)
    index.append(rec)

for n in sorted(c02_ov["unique"]):
    q, c, m = c02_en[n], c02_cn.get(n), c02_map.get(n)
    if not m:
        sys.exit(f"C02 Q{n} 没有匹配结果（map_c02_unique.json）")
    key = (m["sheet"], int(m["row"]))
    if key not in concepts:
        sys.exit(f"C02 Q{n} 匹配到不存在的知识点 {key}")
    tv = top_vote(q)
    ans, basis = pick_answer(q)
    exp = "（原题未提供解析）"
    if tv:
        exp += f"\n社区投票：{votes_text(q)}。"
        exp += {"vote": "答案取社区投票最高的选项", "pdf": "投票最高项与「选几项」不符，答案取 PDF 给出的答案"}.get(basis, "")
        exp += f"；PDF 给出的答案为 {q['answer']}。" if q["answer"] != ans else "，与 PDF 给出的答案一致。"
        if basis == "vote" and tv["pct"] < 50:
            exp += f"\n⚠ 社区投票最高项只有 {tv['pct']}%，答案存疑。"
    if q.get("image"):
        exp += "\n注意：部分题干或选项在原 PDF 中是图片，此处缺失。"
    rec = {
        "number": n, "label": f"C02-Q{n}", "source": "c02", "dispute": bool(tv and (q["answer"] != ans or tv["pct"] < 50)),
        "type": ("多选" if len(ans) > 1 else "单选") + "\nSAP-C02 补充",
        "answer": ans, "answer_pdf": q["answer"], "votes": q.get("votes", []), "image": q.get("image", False),
        "en": qtext(q), "cn": qtext(c) if c else "（中文题库缺此题）", "explanation": exp,
        "confidence": m["confidence"], "gap": m.get("gap", ""),
        "sheet": m["sheet"], "row": int(m["row"]), "concept": concepts[key],
        "stem_en": q["question"], "stem_cn": c["question"] if c else "",
    }
    items.setdefault(m["sheet"], {}).setdefault(str(key[1]), []).append(rec)
    index.append(rec)

c02_stats = {"unique": len(c02_ov["unique"]), "overlap": len(c02_ov["overlap"]),
             "disputes": sum(1 for r in index if r["source"] == "main" and r["dispute"])} if c02_en else None
bundle = {"source": SOURCE, "total": len(index), "items": items, "index": index, "c02": c02_stats,
          "sheets": [ks["sheet"] for ks in spec["knowledge_sheets"]]}
out = os.path.join(WORK, "qbank_bundle.json")
json.dump(bundle, open(out, "w", encoding="utf-8"), ensure_ascii=False)
conf = {k: sum(1 for r in index if r["confidence"] == k) for k in ("high", "medium", "low")}
covered = sum(len(v) for v in items.values())
print(f"wrote {out}: {len(index)} 题（C02 {c02_stats}），{conf}，覆盖知识点 {covered}/{len(concepts)}，中文缺 {sum(1 for r in index if r['cn'].startswith('（'))} 题")
