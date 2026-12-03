"""为题目→知识点匹配准备批次文件。

用法：python3 -I qbank_prep.py <spec.json> <questions_en.json> <输出目录> <批次数>
输出：
  kp_candidates.tsv   候选知识点（sheet、row、知识模块、知识点、英文名、L4 要素）
  batch_N.txt         每批题目（题号、题干、选项、正确答案、解析摘要）
"""
import sys, json, os, math

SPEC, QFILE, OUTDIR, NB = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
spec = json.load(open(SPEC, encoding="utf-8"))
qs = json.load(open(QFILE, encoding="utf-8"))
os.makedirs(OUTDIR, exist_ok=True)

with open(os.path.join(OUTDIR, "kp_candidates.tsv"), "w", encoding="utf-8") as f:
    f.write("sheet\trow\tmodule\tconcept\ten\tl4\n")
    for ks in spec["knowledge_sheets"]:
        for i, r in enumerate(ks["rows"], 1):
            f.write("\t".join([ks["sheet"], str(i), r["module"], r["concept"], r["en"], r["l4"]]) + "\n")

per = math.ceil(len(qs) / NB)
for b in range(NB):
    chunk = qs[b * per:(b + 1) * per]
    if not chunk:
        continue
    out = []
    for q in chunk:
        lines = [f"### Q{q['number']}" + (f" [{q['tag']}]" if q.get("tag") else "")]
        lines.append(q["question"])
        lines += q["options"]
        lines.append(f"ANSWER: {q['answer'] or '(none)'}")
        if q.get("explanation"):
            exp = q["explanation"].replace("\n", " ")
            lines.append("EXPLANATION: " + (exp[:600] + "…" if len(exp) > 600 else exp))
        out.append("\n".join(lines))
    path = os.path.join(OUTDIR, f"batch_{b + 1}.txt")
    open(path, "w", encoding="utf-8").write("\n\n".join(out) + "\n")
    print(path, f"Q{chunk[0]['number']}–Q{chunk[-1]['number']}", len(chunk), "题",
          sum(len(x) for x in out) // 1000, "k chars")
