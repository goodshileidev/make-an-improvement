import sys, json, os
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

MAP, QFILE, ROWSFILE, OUTDIR, OUT = sys.argv[1:6]
qs = {q["number"]: q for q in json.load(open(QFILE))}
maps = json.load(open(MAP))["mappings"]
rows = json.load(open(ROWSFILE))

idx_of = {}
counts = {}
for r in rows:
    counts[r["sheet"]] = counts.get(r["sheet"], 0) + 1
    idx_of[(r["sheet"], r["row"])] = counts[r["sheet"]]

FONT = "Arial"
thin = Side(style="thin", color="BFBFBF")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "题目-考点索引"
widths = [8, 12, 10, 58, 20, 32, 30, 10]
for i, w in enumerate(widths, 1):
    ws.column_dimensions[get_column_letter(i)].width = w
ws.sheet_view.showGridLines = False
ws.merge_cells("A1:H1")
ws["A1"] = "AWS MLA-C01 · 270 题 → 知识点索引（自动匹配，供参考）"
ws["A1"].font = Font(name=FONT, size=14, bold=True, color="1F3864")
ws.row_dimensions[1].height = 24
headers = ["题号", "题型", "正确答案", "题干摘要（英文）", "知识库文件", "对应工作表", "知识点", "匹配置信度"]
for i, h in enumerate(headers, 1):
    c = ws.cell(3, i, h)
    c.font = Font(name=FONT, size=10, bold=True, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor="2F5496")
    c.alignment = Alignment(horizontal="center", vertical="center")
    c.border = BORDER
ws.freeze_panes = "A4"

sheet_lookup = {}
for sheet in {m["sheet"] for m in maps}:
    path = os.path.join(OUTDIR, sheet + ".xlsx")
    names = openpyxl.load_workbook(path, read_only=True).sheetnames
    sheet_lookup[sheet] = names

for idx, m in enumerate(maps, 4):
    q = qs[m["q"]]
    kind = "Case Study" if q.get("case_study") or q.get("tag") == "CASE STUDY" else ("Hotspot" if q.get("tag") == "HOTSPOT" else "选择题")
    ans = q["answer"] if q["answer"] else "见解析"
    summary = " ".join(q["question"].split())[:180]
    prefix = f"{idx_of[(m['sheet'], m['row'])]:02d}_"
    candidates = [n for n in sheet_lookup[m["sheet"]] if n.startswith(prefix)]
    sheet_name = candidates[0] if candidates else prefix
    vals = [q["number"], kind, ans, summary, m["sheet"] + ".xlsx", sheet_name, m["title"], m["confidence"]]
    for i, v in enumerate(vals, 1):
        c = ws.cell(idx, i, v)
        c.font = Font(name=FONT, size=10, bold=(i == 1))
        c.alignment = Alignment(wrap_text=(i == 4), vertical="top",
                                horizontal="center" if i in (1, 2, 3, 8) else "left")
        c.border = BORDER
    ws.row_dimensions[idx].height = 30
ws.auto_filter.ref = f"A3:H{3+len(maps)}"
wb.save(OUT)
print("saved", OUT, len(maps))
