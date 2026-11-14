import sys, os, re, math
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

SRC, OUTDIR = sys.argv[1], sys.argv[2]
NOSPLIT = {"00_学习导航"}
GROUP_COLS = ["考试领域", "领域权重", "知识模块"]
TITLE_COLS = ["AWS 服务/技术", "知识点/技术", "审计对象/流程/技术", "概念/技术",
              "对比主题", "概念/算法", "重点主题", "资料名称/说明", "资料类别"]
PRIORITY_COLS = ["学习优先级", "优先级"]
STATUS_COLS = ["学习状态"]

FONT = "Arial"
C_TITLE = "1F3864"
C_HEAD = "2F5496"
C_LABEL = "DEEAF6"
C_GROUP = "DEEAF6"
thin = Side(style="thin", color="BFBFBF")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)

def cjk_units(s):
    return sum(2 if ord(ch) > 0x2E80 else 1 for ch in str(s))

def est_lines(text, width):
    if text is None:
        return 1
    n = 0
    for para in str(text).split("\n"):
        n += max(1, math.ceil(cjk_units(para) / max(width, 1)))
    return n

def sanitize(name):
    name = re.sub(r"\s*/\s*", "·", name)
    name = re.sub(r"[\[\]:*?\\]", " ", name)
    name = re.sub(r"\s+", " ", name).strip()
    if len(name) > 31:
        name = name[:30].rstrip(" -_·") + "…"
    return name or "Sheet"

def style_cell(c, bold=False, size=10, color="000000", fill=None,
               wrap=True, align="left", border=True, underline=None):
    c.font = Font(name=FONT, bold=bold, size=size, color=color,
                  underline=underline)
    c.alignment = Alignment(wrap_text=wrap, vertical="top", horizontal=align)
    if fill:
        c.fill = PatternFill("solid", fgColor=fill)
    if border:
        c.border = BORDER

def set_widths(ws, widths):
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w

def make_nav(ws, rows):
    ws.title = "学习导航"
    set_widths(ws, [40, 12, 60, 70, 10, 12])
    for i, row in enumerate(rows, 1):
        for j, v in enumerate(row, 1):
            if v is not None:
                ws.cell(i, j, v)
    for i, row in enumerate(rows, 1):
        filled = [j for j, v in enumerate(row[:6], 1) if v is not None]
        if filled == [1]:
            ws.merge_cells(start_row=i, start_column=1, end_row=i, end_column=6)
    for r in range(1, ws.max_row + 1):
        for c in range(1, 7):
            cell = ws.cell(r, c)
            if cell.value is None:
                continue
            v = str(cell.value)
            style_cell(cell, bold=(r == 1 or v in ("使用说明",)),
                       size=11 if r == 1 else 10,
                       color=C_TITLE if r == 1 else "000000",
                       border=(r != 1 and r != 2))
            if r == 4:
                style_cell(cell, bold=True, fill=C_HEAD, color="FFFFFF",
                           align="center")
        if r == 1:
            ws.row_dimensions[r].height = 30
    ws.freeze_panes = "A5"
    ws.sheet_view.showGridLines = False

def make_catalog(wb, sheet, entries, group_cols):
    ws = wb.create_sheet("目录")
    set_widths(ws, [8, 26, 40, 10, 11, 11, 12])
    ws.sheet_view.showGridLines = False
    ws.merge_cells("A1:G1")
    ws["A1"] = f"{sheet} — 知识点拆分目录"
    style_cell(ws["A1"], bold=True, size=14, color=C_TITLE, border=False)
    ws.row_dimensions[1].height = 24
    if group_cols:
        gvals = {c: " / ".join(sorted({e["fields"].get(c, "") for e in entries
                                       if e["fields"].get(c)}))
                 for c in group_cols}
        ws.merge_cells("A2:G2")
        ws["A2"] = "   ｜   ".join(f"{c}：{gvals[c]}" for c in group_cols)
        style_cell(ws["A2"], size=10, fill=C_GROUP)
        ws.row_dimensions[2].height = max(
            15 * est_lines(ws["A2"].value, 140), 20)
    if group_cols:
        note = ("说明：考试领域 / 领域权重 / 知识模块 为重复列，已从明细表中去除，"
                "仅在每个条目工作表顶部保留一次；每个条目单独一个工作表。")
    else:
        note = ("说明：本表为辅助表，每个条目单独一个工作表，"
                "字段与主工作簿逐项一致。")
    ws.merge_cells("A3:G3")
    ws["A3"] = note
    style_cell(ws["A3"], size=9, color="7F7F7F", border=False)
    ws.row_dimensions[3].height = 16
    headers = ["序号", "分组（知识模块/主题）", "知识点（工作表）",
               "学习优先级", "学习状态"]
    for i, h in enumerate(headers, 1):
        c = ws.cell(4, i, h)
        style_cell(c, bold=True, color="FFFFFF", fill=C_HEAD, align="center")
    ws.row_dimensions[4].height = 20
    for idx, e in enumerate(entries, 1):
        r = idx + 4
        group_label = " / ".join(e["fields"].get(c, "") for c in group_cols
                                 if e["fields"].get(c))
        vals = [idx, group_label, e["sheet"], e["priority"], e["status"]]
        for j, v in enumerate(vals, 1):
            c = ws.cell(r, j, v)
            style_cell(c, size=10, align="center" if j in (1, 4, 5) else "left")
            if idx % 2 == 0:
                c.fill = PatternFill("solid", fgColor="F7FAFD")
        link = ws.cell(r, 3)
        link.hyperlink = f"#'{e['sheet']}'!A1"
        style_cell(link, size=10, color="0563C1", underline="single")
        ws.row_dimensions[r].height = max(
            15 * est_lines(group_label, 26), 20)
    ws.freeze_panes = "A5"
    ws.auto_filter.ref = f"A4:E{4 + len(entries)}"

def make_row_sheet(wb, e, group_cols):
    ws = wb.create_sheet(e["sheet"])
    set_widths(ws, [20, 72, 12, 62])
    ws.sheet_view.showGridLines = False
    ws.merge_cells("A1:D1")
    ws["A1"] = f"{e['idx']:02d}. {e['title']}"
    style_cell(ws["A1"], bold=True, size=14, color=C_TITLE, border=False)
    ws.row_dimensions[1].height = 26
    bits = [(c, e["fields"].get(c)) for c in group_cols if e["fields"].get(c)]
    if bits:
        ws.merge_cells("A2:D2")
        ws["A2"] = "   ｜   ".join(f"{c}：{v}" for c, v in bits)
        style_cell(ws["A2"], size=10, fill=C_GROUP)
        ws.row_dimensions[2].height = max(
            15 * est_lines(ws["A2"].value, 120), 20)
    r = 4
    for h in e["header"]:
        if not h or h in group_cols or h not in e["fields"]:
            continue
        a = ws.cell(r, 1, h)
        style_cell(a, bold=True, fill=C_LABEL)
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=4)
        v = e["fields"][h]
        b = ws.cell(r, 2, v)
        style_cell(b, size=10)
        if isinstance(v, str) and v.startswith(("http://", "https://")):
            b.hyperlink = v
            style_cell(b, size=10, color="0563C1", underline="single")
        for c in range(2, 5):
            ws.cell(r, c).border = BORDER
        ws.row_dimensions[r].height = min(15 * est_lines(v, 140) + 6, 400)
        r += 1
    return ws

src_wb = openpyxl.load_workbook(SRC)
os.makedirs(OUTDIR, exist_ok=True)
summary = []
for sheet in src_wb.sheetnames:
    src = src_wb[sheet]
    rows = list(src.iter_rows(values_only=True))
    header = [str(c).strip() if c is not None else "" for c in rows[0]]
    if sheet in NOSPLIT:
        out = openpyxl.Workbook()
        make_nav(out.active, rows)
        out.save(os.path.join(OUTDIR, f"{sheet}.xlsx"))
        summary.append((sheet, 1, "原样保留"))
        continue
    group_cols = [c for c in GROUP_COLS if c in header]
    title_col = next((c for c in TITLE_COLS if c in header),
                     header[0] if header else "")
    prio_col = next((c for c in PRIORITY_COLS if c in header), None)
    stat_col = next((c for c in STATUS_COLS if c in header), None)
    entries, used = [], set()
    for row in rows[1:]:
        fields = {}
        for h, v in zip(header, row):
            if h and v is not None and str(v).strip() != "":
                fields[h] = v if isinstance(v, str) else str(v)
        if not fields:
            continue
        title = str(fields.get(title_col) or "未命名条目").strip()
        base = sanitize(f"{len(entries)+1:02d}_{title}")
        name, n = base[:31], 2
        while name in used:
            suffix = f"_{n}"
            name = sanitize(f"{len(entries)+1:02d}_{title}")[:31 - len(suffix)] + suffix
            n += 1
        used.add(name)
        entries.append({
            "idx": len(entries) + 1, "header": header, "fields": fields,
            "title": title, "sheet": name,
            "group": " / ".join(str(fields.get(c, "")) for c in group_cols
                                if fields.get(c)) or title,
            "priority": str(fields.get(prio_col, "")) if prio_col else "",
            "status": str(fields.get(stat_col, "未开始")) if stat_col else "",
        })
    out = openpyxl.Workbook()
    out.remove(out.active)
    make_catalog(out, sheet, entries, group_cols)
    for e in entries:
        make_row_sheet(out, e, group_cols)
    out.save(os.path.join(OUTDIR, f"{sheet}.xlsx"))
    summary.append((sheet, len(entries) + 1, f"{len(entries)} 行"))

print(f"done {SRC} -> {OUTDIR}")
for s, n, desc in summary:
    print(f"  {s}: {n} sheets ({desc})")
