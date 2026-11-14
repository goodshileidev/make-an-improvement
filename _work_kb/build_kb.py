import sys, json, math, re, os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

SPEC, OUT = sys.argv[1], sys.argv[2]
d = json.load(open(SPEC, encoding="utf-8"))

HDR_FILL = "1F4E78"
ALT_FILL = "F7FAFD"
TITLE_COLOR = "17365D"

def cjk_units(s):
    n = 0
    for ch in str(s):
        n += 2 if ord(ch) > 0x2E80 else 1
    return n

def est_lines(text, width):
    if not text:
        return 1
    lines = 0
    for para in str(text).split("\n"):
        lines += max(1, math.ceil(cjk_units(para) / max(width * 1.0, 1)))
    return lines

def style_header(ws, headers, widths, height=42):
    for i, (h, w) in enumerate(zip(headers, widths), 1):
        c = ws.cell(1, i, h)
        c.font = Font(bold=True, color="FFFFFF", size=11)
        c.fill = PatternFill("solid", fgColor=HDR_FILL)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.row_dimensions[1].height = height
    ws.freeze_panes = "A2"
    ws.sheet_view.showGridLines = False

def style_body(ws, row, values, widths, bold_cols=(1,)):
    fill = ALT_FILL if (row % 2 == 0) else None
    for i, v in enumerate(values, 1):
        c = ws.cell(row, i, v)
        c.font = Font(bold=(i in bold_cols), size=11)
        c.alignment = Alignment(vertical="top", wrap_text=True)
        if fill:
            c.fill = PatternFill("solid", fgColor=fill)

def fit_height(ws, row, values, widths, cap=340):
    lines = max(est_lines(v, widths[i - 1]) for i, v in enumerate(values, 1) if v)
    ws.row_dimensions[row].height = min(max(15 * lines + 6, 30), cap)

wb = openpyxl.Workbook()
wb.remove(wb.active)
domains = d["domains"]

# ---------- 00 学习导航 ----------
nav = wb.create_sheet("00_学习导航")
nav_widths = [34, 12, 34, 65, 12, 16]
for i, w in enumerate(nav_widths, 1):
    nav.column_dimensions[get_column_letter(i)].width = w
nav.sheet_view.showGridLines = False
nav.merge_cells("A1:F1")
nav["A1"] = d["title"]
nav["A1"].font = Font(bold=True, size=18, color=TITLE_COLOR)
nav.row_dimensions[1].height = 30
nav.merge_cells("A2:F2")
nav["A2"] = d["subtitle"]
nav["A2"].font = Font(size=11, color="595959")
nav.row_dimensions[2].height = 22
nav_headers = ["领域", "权重", "学习目标", "建议掌握内容", "优先级", "学习状态"]
for i, h in enumerate(nav_headers, 1):
    c = nav.cell(4, i, h)
    c.font = Font(bold=True, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor=HDR_FILL)
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
nav.row_dimensions[4].height = 22
r = 5
for i, dom in enumerate(domains):
    vals = [dom["name"], dom["weight"], dom["goal"], dom["content"], "高", "未开始"]
    for j, v in enumerate(vals, 1):
        c = nav.cell(r, j, v)
        c.font = Font(bold=(j == 1))
        c.alignment = Alignment(vertical="top", wrap_text=True,
                                horizontal="center" if j in (2, 5, 6) else "left")
        if i % 2 == 0:
            c.fill = PatternFill("solid", fgColor=ALT_FILL)
    nav.row_dimensions[r].height = max(
        15 * est_lines(dom["content"], 65), 15 * est_lines(dom["goal"], 34), 24)
    r += 1
r += 1
nav.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
c = nav.cell(r, 1, "使用说明")
c.font = Font(bold=True, color="FFFFFF", size=12)
c.fill = PatternFill("solid", fgColor=HDR_FILL)
c.alignment = Alignment(vertical="center")
nav.row_dimensions[r].height = 22
r += 1
notes = d.get("nav_notes") or []
for n in notes:
    nav.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
    c = nav.cell(r, 1, n)
    c.font = Font(size=11)
    c.alignment = Alignment(vertical="top", wrap_text=True)
    nav.row_dimensions[r].height = max(15 * est_lines(n, 120), 20)
    r += 1
nav.freeze_panes = "A5"

# ---------- 领域知识表 ----------
kw = [25, 10, 22, 28, 34, 44, 48, 62, 48, 48, 54, 48, 12, 48, 14, 40]
concept_header = d.get("concept_header", "知识点/技术")
exam_header = d.get("exam_header", f"{d['cert']} 考试判断点")
kheaders = ["考试领域", "领域权重", "知识模块", concept_header, "英文名称", "L4 子功能/组件",
            "功能说明", "L5 技术原理/关键知识", "关键配置/术语", "典型业务场景",
            exam_header, "易混淆概念/区别", "学习优先级", "范围/版本备注", "学习状态", "个人笔记"]
for ks in d["knowledge_sheets"]:
    ws = wb.create_sheet(ks["sheet"])
    style_header(ws, kheaders, kw)
    weight = next((x["weight"] for x in domains if x["name"] == ks["domain"]), "—")
    for i, row in enumerate(ks["rows"], start=2):
        vals = [ks["domain"], weight, row["module"], row["concept"], row.get("en", ""),
                row.get("l4", ""), row["desc"], row["l5"], row.get("terms", ""),
                row.get("scenario", ""), row["exam_tip"], row.get("confusion", ""),
                row.get("priority", "中"), row.get("note", ""), "未开始", ""]
        style_body(ws, i, vals, kw)
        fit_height(ws, i, vals, kw)
    ws.auto_filter.ref = f"A1:P{max(len(ks['rows']) + 1, 2)}"

# ---------- 对比 / 基础 / 重点 / 资料 ----------
specs = [
    ("comparisons", ["对比主题", "核心区别", "考试场景判断"], [38, 80, 80],
     lambda r: [r["topic"], r["diff"], r["judge"]]),
    ("basics", ["知识模块", "概念/算法", "功能/定义", "公式/关联算法", "考试关键点"],
     [20, 32, 58, 48, 65],
     lambda r: [r["module"], r["concept"], r["definition"], r.get("formula", ""), r["exam"]]),
    ("focus", ["考试领域", "重点主题", "需要掌握的知识", "优先级", "自测/易错提醒", "学习状态"],
     [28, 36, 82, 12, 70, 16],
     lambda r: [r["domain"], r["topic"], r["know"], r.get("priority", "高"), r["trap"], "未开始"]),
    ("resources", ["资料类别", "资料名称/说明", "官方链接", "用途/备注"], [22, 58, 76, 75],
     lambda r: [r["category"], r["name"], r.get("url", ""), r.get("use", "")]),
]
for key, headers, widths, mapper in specs:
    block = d.get(key)
    if not block:
        continue
    ws = wb.create_sheet(block["sheet"])
    style_header(ws, headers, widths)
    for i, row in enumerate(block["rows"], start=2):
        vals = mapper(row)
        style_body(ws, i, vals, widths, bold_cols=(1, 2) if key in ("comparisons", "basics") else (1,))
        fit_height(ws, i, vals, widths, cap=260)
        if key == "resources" and row.get("url"):
            c = ws.cell(i, 3)
            c.hyperlink = row["url"]
            c.font = Font(color="0563C1", underline="single", size=11)
    ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{max(len(block['rows']) + 1, 2)}"

# ---------- 校验 ----------
names = [s.title for s in wb.worksheets]
assert len(names) == len(set(names)), names
for s in names:
    assert len(s) <= 31, s
wb.save(OUT)
rows = sum(len(s["rows"]) for s in d["knowledge_sheets"])
print(f"saved {OUT}: sheets={len(names)} knowledge_rows={rows} "
      f"compare={len(d['comparisons']['rows'])} basics={len(d['basics']['rows'])} "
      f"focus={len(d['focus']['rows'])} resources={len(d['resources']['rows'])}")
