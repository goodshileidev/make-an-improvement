"""校验题库产出：索引超链接能跳转、目录题数合计、知识点表题目数、缩放 200%。

用法：python verify_qbank_outputs.py <证书目录>...（如 ../AWS-SAP-C03 ../AWS-DOP-C02）
"""
import sys, os, re, json, zipfile
import openpyxl

errs_total = 0
for cert in sys.argv[1:]:
    split = os.path.join(cert, "知识库拆分")
    errs = []
    bundle_path = os.path.join(cert, "_work", "qbank_bundle.json")
    qb = json.load(open(bundle_path, encoding="utf-8")) if os.path.exists(bundle_path) else None
    sheet_names, cat_sum = {}, 0
    for f in sorted(os.listdir(split)):
        if not f.endswith(".xlsx") or f.startswith("~$"):
            continue
        path = os.path.join(split, f)
        with zipfile.ZipFile(path) as z:
            for n in z.namelist():
                if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", n):
                    xml = z.read(n).decode("utf-8")
                    if 'zoomScale="200"' not in xml:
                        errs.append(f"{f}/{n}: 缩放不是 200%")
        if qb and f[:-5] in qb["sheets"]:
            wb = openpyxl.load_workbook(path)
            sheet_names[f] = set(wb.sheetnames)
            cat = wb["目录"]
            head = [c.value for c in cat[4]]
            col = head.index("题库考题数") + 1 if "题库考题数" in head else None
            if not col:
                errs.append(f"{f}: 目录缺少「题库考题数」列")
                continue
            for r in range(5, cat.max_row + 1):
                idx, name, cnt = cat.cell(r, 1).value, cat.cell(r, 3).value, cat.cell(r, col).value
                if not name:
                    continue
                cat_sum += cnt or 0
                want = len(qb["items"].get(f[:-5], {}).get(str(idx), []))
                if cnt != want:
                    errs.append(f"{f} 目录 {name}: 题数 {cnt} ≠ bundle {want}")
                ws = wb[name]
                rows = [str(ws.cell(rr, 1).value or "") for rr in range(1, ws.max_row + 1)]
                qrows = [x for x in rows if re.match(r"^(C02-)?Q\d+\n", x)]
                if len(qrows) != want:
                    errs.append(f"{f}/{name}: 题目行 {len(qrows)} ≠ {want}")
    if qb:
        if cat_sum != qb["total"]:
            errs.append(f"目录题数合计 {cat_sum} ≠ 总题数 {qb['total']}")
        idx = openpyxl.load_workbook(os.path.join(split, "题目-考点索引.xlsx"))
        nlinks = 0
        for wsname, col in (("题目-考点索引", 8), ("知识点考题统计", 3)):
            ws = idx[wsname]
            for r in range(1, ws.max_row + 1):
                h = ws.cell(r, col).hyperlink
                if not h:
                    continue
                nlinks += 1
                target, loc = h.target, (h.location or "").split("!")[0].strip("'")
                if target not in sheet_names:
                    errs.append(f"索引 {wsname} 行{r}: 目标文件不存在 {target}")
                elif loc not in sheet_names[target]:
                    errs.append(f"索引 {wsname} 行{r}: {target} 里没有工作表 {loc}")
        rows = idx["题目-考点索引"].max_row - 3
        if rows != qb["total"]:
            errs.append(f"索引行数 {rows} ≠ 总题数 {qb['total']}")
    print(f"{os.path.basename(os.path.abspath(cert))}: 题库 {qb['total'] if qb else '—'} 题，目录合计 {cat_sum}，"
          f"索引超链接 {nlinks if qb else 0} 个，错误 {len(errs)}")
    for e in errs[:15]:
        print("   E:", e)
    errs_total += len(errs)
sys.exit(1 if errs_total else 0)
