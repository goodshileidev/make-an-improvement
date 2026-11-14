import sys, os, openpyxl

SRC, OUTDIR = sys.argv[1], sys.argv[2]
NO_SPLIT = {"00_学习导航"}
src = openpyxl.load_workbook(SRC)
errs, total_files, total_rows = [], 0, 0

for sheet in src.sheetnames:
    path = os.path.join(OUTDIR, f"{sheet}.xlsx")
    if not os.path.exists(path):
        errs.append(f"missing {path}")
        continue
    total_files += 1
    out = openpyxl.load_workbook(path)
    names = out.sheetnames
    if len(names) != len(set(names)):
        errs.append(f"{sheet}: duplicate sheet names")
    for n in names:
        if len(n) > 31:
            errs.append(f"{sheet}: sheet name too long {n}")
    if sheet in NO_SPLIT:
        if len(names) != 1:
            errs.append(f"{sheet}: expected 1 sheet, got {len(names)}")
        if names[0] != "学习导航":
            errs.append(f"{sheet}: nav sheet title {names[0]}")
        continue
    rows = [r for r in src[sheet].iter_rows(min_row=2, values_only=True)
            if any(v is not None and str(v).strip() for v in r)]
    if names[0] != "目录":
        errs.append(f"{sheet}: first sheet {names[0]} != 目录")
    if len(names) != len(rows) + 1:
        errs.append(f"{sheet}: {len(names) - 1} row sheets != {len(rows)} rows")
        continue
    total_rows += len(rows)
    cat = out["目录"]
    n_cat = sum(1 for r in range(5, cat.max_row + 1) if cat.cell(r, 1).value)
    if n_cat != len(rows):
        errs.append(f"{sheet}: catalog {n_cat} != {len(rows)}")
    header = [c.value for c in src[sheet][1]]
    for i, row in enumerate(rows):
        vals = [v for v in row if v is not None and str(v).strip()]
        ws = out.worksheets[i + 1]
        text = "\n".join(str(c.value) for r in ws.iter_rows() for c in r
                         if c.value is not None)
        for v in vals:
            s = str(v).strip()
            if s not in text and s.replace("/", "·") not in text:
                errs.append(f"{sheet}#{i+1}: value lost: {s[:40]}")
                break
    # catalog hyperlinks resolve
    for r in range(5, cat.max_row + 1):
        c = cat.cell(r, 3)
        if c.value and c.value not in names:
            errs.append(f"{sheet}: catalog link target missing {c.value}")

print(f"{os.path.basename(SRC)}: files={total_files} row_sheets={total_rows} "
      f"errors={len(errs)}")
for e in errs[:20]:
    print("  E:", e)
sys.exit(1 if errs else 0)
