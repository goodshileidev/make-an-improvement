import json, os, sys, re
import openpyxl
OUTDIR = sys.argv[1]
qs = {q["number"]: q for q in json.load(open("_work/udemy_questions.json"))}
maps = json.load(open("_work/udemy_map.json"))["mappings"]
expected = {m["q"] for m in maps}
wrong = {n for n, q in qs.items() if q["status"].lower() == "incorrect"}
assert expected == wrong, (sorted(expected ^ wrong))
found = {}
problems = []
for fn in sorted(os.listdir(OUTDIR)):
    if not re.match(r"0\d_.*\.xlsx$", fn):
        continue
    wb = openpyxl.load_workbook(os.path.join(OUTDIR, fn), read_only=True)
    for sn in wb.sheetnames:
        if sn == "目录":
            continue
        ws = wb[sn]
        rows = list(ws.iter_rows(values_only=True))
        insec = False
        for row in rows:
            a = row[0] if row else None
            if isinstance(a, str) and a.startswith("Udemy 练习错题"):
                insec = True
                continue
            if isinstance(a, str) and a.startswith("相关考题与考点"):
                insec = False
            if isinstance(a, str) and a.startswith("注：Q"):
                continue
            if insec and isinstance(a, str) and re.fullmatch(r"Q\d+", a.strip()):
                n = int(a[1:])
                found.setdefault(n, []).append((fn, sn))
    wb.close()
dups = {n: v for n, v in found.items() if len(v) > 1}
missing = expected - set(found)
extra = set(found) - expected
print("sheets with udemy section:", len({v[0] for vs in found.values() for v in vs}))
print("found:", len(found), "expected:", len(expected))
print("missing:", sorted(missing))
print("extra:", sorted(extra))
print("duplicates:", dups)
# catalogue counts
for fn in sorted(os.listdir(OUTDIR)):
    if not re.match(r"0\d_.*\.xlsx$", fn): continue
    wb = openpyxl.load_workbook(os.path.join(OUTDIR, fn), read_only=True)
    ws = wb["目录"]
    rows = list(ws.iter_rows(min_row=4, values_only=True))
    tot = sum((r[5] or 0) for r in rows if isinstance(r[5], (int, float)))
    pdf = sum((r[4] or 0) for r in rows if isinstance(r[4], (int, float)))
    print(f"{fn}: pdf={pdf} udemy={tot}")
    wb.close()
