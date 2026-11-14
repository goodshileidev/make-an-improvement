import sys, json, os
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

QFILE, MAPFILE, ROWSFILE, OUTDIR, OUT = sys.argv[1:6]
qs = {q["number"]: q for q in json.load(open(QFILE))}
maps = json.load(open(MAPFILE))["mappings"]
rows = json.load(open(ROWSFILE))

total = len(qs)
incorrect = sum(1 for q in qs.values() if q["status"].lower() == "incorrect")
correct = total - incorrect

idx_of, counts = {}, {}
for r in rows:
    counts[r["sheet"]] = counts.get(r["sheet"], 0) + 1
    idx_of[(r["sheet"], r["row"])] = counts[r["sheet"]]

FONT = "Arial"
thin = Side(style="thin", color="BFBFBF")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "错题清单"
widths = [8, 30, 34, 40, 52, 64, 52, 52, 20, 30, 10]
for i, w in enumerate(widths, 1):
    ws.column_dimensions[get_column_letter(i)].width = w
ws.sheet_view.showGridLines = False
last = get_column_letter(len(widths))
ws.merge_cells(f"A1:{last}1")
ws["A1"] = "Udemy · Practice Exam 1 · 错题与考点标注"
ws["A1"].font = Font(name=FONT, size=15, bold=True, color="833C0B")
ws.row_dimensions[1].height = 26
ws.merge_cells(f"A2:{last}2")
ws["A2"] = (f"共 {total} 题：答对 {correct} 题，答错 {incorrect} 题"
            f"（正确率 {correct / total:.1%}）。下表仅列答错的 {incorrect} 题，"
            f"每题已按考点标注到对应知识库文件的对应工作表。")
ws["A2"].font = Font(name=FONT, size=10, color="595959")
ws["A2"].alignment = Alignment(wrap_text=True, vertical="top")
ws.row_dimensions[2].height = 18

headers = ["题号", "领域（Udemy）", "你的选择", "正确答案", "题目（英文原文）", "选项（✔=正确，✘=你的错选）",
           "正确答案解析（英文原文）", "你的错选解析（英文原文）", "对应文件", "对应工作表", "匹配置信度"]
for i, h in enumerate(headers, 1):
    c = ws.cell(4, i, h)
    c.font = Font(name=FONT, size=10, bold=True, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor="C55A11")
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    c.border = BORDER
ws.row_dimensions[4].height = 30
ws.freeze_panes = "A5"

sheet_cache = {}
def sheet_name_for(m):
    sheet = m["sheet"]
    if sheet not in sheet_cache:
        sheet_cache[sheet] = openpyxl.load_workbook(
            os.path.join(OUTDIR, sheet + ".xlsx"), read_only=True).sheetnames
    prefix = f"{idx_of[(m['sheet'], m['row'])]:02d}_"
    return next((n for n in sheet_cache[sheet] if n.startswith(prefix)), prefix)

def uniq(opts):
    out, seen = [], set()
    for o in opts:
        t = (o["explanation"] or "").strip()
        if t and t not in seen:
            seen.add(t)
            out.append(t)
    return "\n\n".join(out)

for i, m in enumerate(sorted(maps, key=lambda x: x["q"]), 5):
    q = qs[m["q"]]
    chosen = [o for o in q["options"] if o["kind"] == "user" or "Your selection is correct" in o["mark"]]
    correct_o = [o for o in q["options"] if o["kind"] == "correct"]
    your = "\n".join("- " + o["text"] for o in chosen) or "（未作答）"
    right = "\n".join("- " + o["text"] for o in correct_o)
    opts = "\n".join(("✔ " if o["kind"] == "correct" else ("✘ " if o["kind"] == "user" else "· ")) + o["text"]
                     for o in q["options"])
    ce = uniq(correct_o) or "（原题未提供解析）"
    we = uniq([o for o in chosen if o["kind"] != "correct"]) or "（未作答）"
    vals = [f"Q{m['q']}", q["domain"], your, right, q["question"], opts, ce, we,
            m["sheet"] + ".xlsx", sheet_name_for(m), m["confidence"]]
    for j, v in enumerate(vals, 1):
        c = ws.cell(i, j, v)
        c.font = Font(name=FONT, size=10, bold=(j == 1))
        c.alignment = Alignment(wrap_text=j not in (9, 10, 11), vertical="top",
                                horizontal="center" if j in (1, 11) else "left")
        c.border = BORDER
    lines = max(len(q["question"]) / 52, len(opts) / 62, len(ce) / 50, len(we) / 50,
                len(your) / 33, len(right) / 38, 1)
    ws.row_dimensions[i].height = min(15 * lines + 8, 460)
    if m["confidence"] == "low":
        ws.cell(i, 11).fill = PatternFill("solid", fgColor="FFF2CC")

ws.auto_filter.ref = f"A4:{last}{4 + len(maps)}"
wb.save(OUT)
print("saved", OUT, len(maps))
