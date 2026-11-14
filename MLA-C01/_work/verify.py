import sys, json, glob, os
import openpyxl

SRC, OUTDIR, ROWSFILE, MAPFILE = sys.argv[1:5]
GROUP = {"考试领域", "领域权重", "知识模块"}
src = openpyxl.load_workbook(SRC)
rows = json.load(open(ROWSFILE))
maps = json.load(open(MAPFILE))["mappings"]
expected_q = {}
for m in maps:
    expected_q[(m["sheet"], m["row"])] = expected_q.get((m["sheet"], m["row"]), 0) + 1

problems = []
total_rows = 0
for sheet in [s for s in src.sheetnames if s != "00_学习导航"]:
    path = os.path.join(OUTDIR, sheet + ".xlsx")
    if not os.path.exists(path):
        problems.append(f"missing file {path}")
        continue
    wb = openpyxl.load_workbook(path)
    entries = [r for r in rows if r["sheet"] == sheet]
    total_rows += len(entries)
    if len(wb.sheetnames) != len(entries) + 1:
        problems.append(f"{sheet}: sheets {len(wb.sheetnames)} != rows+1 {len(entries)+1}")
    for pos, e in enumerate(entries, 1):
        # locate sheet by title prefix index
        prefix = f"{pos:02d}_"
        cands = [n for n in wb.sheetnames if n.startswith(prefix)]
        if len(cands) != 1:
            problems.append(f"{sheet} row {e['row']}: sheet lookup {cands}")
            continue
        ws = wb[cands[0]]
        text = "\n".join(str(c.value) for row in ws.iter_rows() for c in row if c.value is not None)
        for k, v in e["fields"].items():
            if k in GROUP:
                if v not in text:
                    problems.append(f"{sheet} row {e['row']}: group value missing {k}={v}")
            elif v.replace("\n", " ")[:40] not in text.replace("\n", " "):
                problems.append(f"{sheet} row {e['row']}: field {k} value missing")
        nq = expected_q.get((sheet, e["row"]), 0)
        if nq and f"共 {nq} 题" not in text:
            problems.append(f"{sheet} row {e['row']}: question count mismatch (expect {nq})")
        for m in maps:
            if (m["sheet"], m["row"]) == (sheet, e["row"]) and f"Q{m['q']}" not in text:
                problems.append(f"{sheet} row {e['row']}: question Q{m['q']} missing")
print("rows checked", total_rows, "problems", len(problems))
for p in problems[:30]:
    print(" -", p)
