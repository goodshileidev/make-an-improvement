import sys, json, os, re, math
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.hyperlink import Hyperlink

SRC = sys.argv[1]
OUTDIR = sys.argv[2]
MAPFILE = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] != "-" else None

GROUP_COLS = ["考试领域", "领域权重", "知识模块"]
SHEETS = ["00_学习导航", "01_数据准备", "02_模型开发", "03_部署与编排", "04_监控与安全",
          "05_服务对比", "06_ML基础", "07_考试重点", "08_范围与资料"]
NOSPLIT = {"00_学习导航"}

FONT = "Arial"
C_TITLE = "1F3864"
C_HEAD = "2F5496"
C_GROUP = "DEEAF6"
C_LABEL = "F2F2F2"
C_QHDR = "EDE7D9"
thin = Side(style="thin", color="BFBFBF")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)

def sanitize(name):
    name = re.sub(r"\s*/\s*", "·", name)
    name = re.sub(r"[\[\]:*?\\]", " ", name)
    name = re.sub(r"\s+", " ", name).strip()
    if len(name) > 31:
        cut = name[:31]
        if " " in cut:
            cut = cut.rsplit(" ", 1)[0]
        name = cut.rstrip(" -_·")
    return name or "Sheet"

questions = []
if MAPFILE:
    qs = {q["number"]: q for q in json.load(open(os.path.join(os.path.dirname(MAPFILE), "questions.json")))}
    for m in json.load(open(MAPFILE))["mappings"]:
        m["data"] = qs[m["q"]]
        questions.append(m)
by_row = {}
for m in questions:
    by_row.setdefault((m["sheet"], m["row"]), []).append((m["data"], m["confidence"]))
    by_row[(m["sheet"], m["row"])].sort(key=lambda t: t[0]["number"])

UDEMY_MAP = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] != "-" else None
udemy_by_row = {}
if UDEMY_MAP:
    base = os.path.dirname(UDEMY_MAP)
    uq = {q["number"]: q for q in json.load(open(os.path.join(base, "udemy_questions.json")))}
    for m in json.load(open(UDEMY_MAP))["mappings"]:
        udemy_by_row.setdefault((m["sheet"], m["row"]), []).append((uq[m["q"]], m["confidence"]))
    for k in udemy_by_row:
        udemy_by_row[k].sort(key=lambda t: t[0]["number"])

def style_cell(c, bold=False, size=10, color="000000", fill=None, wrap=True, align="left", border=True):
    c.font = Font(name=FONT, size=size, bold=bold, color=color)
    c.alignment = Alignment(wrap_text=wrap, vertical="top", horizontal=align)
    if fill:
        c.fill = PatternFill("solid", fgColor=fill)
    if border:
        c.border = BORDER

def est_lines(text, cap):
    total = 0
    for para in str(text).split("\n"):
        units = sum(2 if ord(ch) > 127 else 1 for ch in para)
        total += max(1, math.ceil(units / cap))
    return total

def set_widths(ws, widths):
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w

def make_nav(ws, out):
    wb = out
    ws.title = "学习导航"
    set_widths(ws, [40, 12, 60, 70, 10, 12])
    widths = [40, 12, 60, 70, 10, 12]
    for r in range(1, ws.max_row + 1):
        for c in range(1, 7):
            cell = ws.cell(r, c)
            if cell.value is not None:
                v = str(cell.value)
                style_cell(cell, bold=(r == 1 or v in ("使用说明",)), size=11 if r == 1 else 10,
                           color=C_TITLE if r == 1 else "000000")
                if r == 4:
                    style_cell(cell, bold=True, fill=C_HEAD, color="FFFFFF", align="center")
    ws.freeze_panes = "A5"

def make_catalog(wb, sheet, entries, group_cols, question_counts, udemy_counts):
    ws = wb.create_sheet("目录")
    set_widths(ws, [8, 26, 40, 10, 11, 11, 12])
    title = f"{sheet} — 知识点拆分目录"
    ws.merge_cells("A1:G1")
    ws["A1"] = title
    style_cell(ws["A1"], bold=True, size=14, color=C_TITLE, border=False)
    ws.row_dimensions[1].height = 24
    # group banner
    if group_cols:
        gvals = {}
        for c in group_cols:
            vals = sorted({e["fields"].get(c) for e in entries if e["fields"].get(c)})
            gvals[c] = " / ".join(vals)
        line = "   ｜   ".join(f"{c}：{gvals[c]}" for c in group_cols)
        ws.merge_cells("A2:G2")
        ws["A2"] = line
        style_cell(ws["A2"], size=10, fill=C_GROUP)
    note = ("说明：考试领域 / 领域权重 / 知识模块 为重复列，已从明细表中去除，仅在每个知识点工作表顶部保留一次；"
            "每个知识点单独一个工作表，相关考题按考点自动归入。")
    ws.merge_cells("A3:G3")
    ws["A3"] = note
    style_cell(ws["A3"], size=9, color="7F7F7F", border=False)
    ws["A3"].alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[3].height = 16
    hdr_row = 4
    headers = ["序号", "分组（知识模块/主题）", "知识点（工作表）", "学习优先级", "PDF 考题数", "练习错题数", "学习状态"]
    for i, h in enumerate(headers, 1):
        c = ws.cell(hdr_row, i, h)
        style_cell(c, bold=True, color="FFFFFF", fill=C_HEAD, align="center")
    ws.freeze_panes = f"A{hdr_row+1}"
    for idx, e in enumerate(entries, 1):
        r = hdr_row + idx
        ws.cell(r, 1, idx)
        group_label = " / ".join(e["fields"].get(c, "") for c in group_cols if e["fields"].get(c))
        ws.cell(r, 2, group_label)
        cell = ws.cell(r, 3, e["sheet_name"])
        cell.hyperlink = f"#'{e['sheet_name']}'!A1"
        cell.style = "Hyperlink"
        style_cell(cell, size=10, color="0563C1")
        cell.hyperlink = f"#'{e['sheet_name']}'!A1"
        cell.font = Font(name=FONT, size=10, color="0563C1", underline="single")
        ws.cell(r, 4, e["fields"].get("学习优先级") or e["fields"].get("优先级") or e["fields"].get("优先级", ""))
        ws.cell(r, 5, question_counts.get((sheet, e["row"]), 0))
        ws.cell(r, 6, udemy_counts.get((sheet, e["row"]), 0))
        ws.cell(r, 7, e["fields"].get("学习状态", ""))
        for c in range(1, 8):
            style_cell(ws.cell(r, c), size=10, align="center" if c in (1, 4, 5, 6) else "left")
    ws.auto_filter.ref = f"A{hdr_row}:G{hdr_row+len(entries)}"

def make_row_sheet(wb, e, group_cols, qitems, uitems):
    qs = [q for q, c in qitems]
    ws = wb.create_sheet(e["sheet_name"])
    set_widths(ws, [20, 72, 12, 62])
    ws.sheet_view.showGridLines = False
    # Title
    ws.merge_cells("A1:D1")
    ws["A1"] = f"{e['idx']:02d}. {e['title']}"
    style_cell(ws["A1"], bold=True, size=14, color=C_TITLE, border=False)
    ws.row_dimensions[1].height = 26
    # group context (the de-duplicated columns)
    group_bits = [(c, e["fields"].get(c)) for c in group_cols if e["fields"].get(c)]
    if group_bits:
        ws.merge_cells("A2:D2")
        ws["A2"] = "   ｜   ".join(f"{c}：{v}" for c, v in group_bits)
        style_cell(ws["A2"], size=10, fill=C_GROUP)
        ws.row_dimensions[2].height = 20
    # field table
    r = 4
    for h in e["header"]:
        if h in group_cols or h not in e["fields"]:
            continue
        a = ws.cell(r, 1, h)
        style_cell(a, bold=True, fill=C_LABEL)
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=4)
        b = ws.cell(r, 2, e["fields"][h])
        style_cell(b, size=10)
        for c in range(2, 5):
            ws.cell(r, c).border = BORDER
        # rough height estimate so text is visible before autofit
        txt = e["fields"][h]
        ws.row_dimensions[r].height = min(15 * est_lines(txt, 150) + 4, 400)
        r += 1
    # questions
    r += 1
    if qs:
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
        title = f"相关考题与考点（自动匹配自《AWS MLA-C01 270题 英文》，共 {len(qs)} 题）"
        ws.cell(r, 1, title)
        style_cell(ws.cell(r, 1), bold=True, size=12, color=C_TITLE, fill=C_QHDR)
        ws.row_dimensions[r].height = 22
        r += 1
        low = [q["number"] for q, c in qitems if c == "low"]
        if low:
            ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
            ws.cell(r, 1, "注：Q" + "、Q".join(str(n) for n in low) +
                    " 为低置信度匹配（知识库暂无该服务/概念的独立条目，已归入最接近的考点），仅供参考。")
            style_cell(ws.cell(r, 1), size=9, color="7F7F7F", border=False)
            r += 1
        for i, h in enumerate(["题号", "题目与选项（英文原文）", "正确答案", "考点解析（英文原文）"], 1):
            c = ws.cell(r, i, h)
            style_cell(c, bold=True, color="FFFFFF", fill=C_HEAD, align="center")
        ws.row_dimensions[r].height = 20
        r += 1
        for q in qs:
            ws.cell(r, 1, f"Q{q['number']}")
            body = q["question"]
            if q.get("case_study") or q.get("tag") == "CASE STUDY":
                body = "[Case Study]\n" + body
            elif q.get("tag"):
                body = f"[{q['tag'].title()}]\n" + body
            if q["options"]:
                body += "\n\n" + "\n".join(q["options"])
            ws.cell(r, 2, body)
            ans = q["answer"] if q["answer"] else "见解析（HOTSPOT/拖放题）"
            ws.cell(r, 3, ans)
            ws.cell(r, 4, q["explanation"] or "（原题未提供解析）")
            for c in range(1, 5):
                style_cell(ws.cell(r, c), size=10, align="center" if c in (1, 3) else "left")
            # estimate height from the longest cell, capped
            lines = max(est_lines(body, 80), est_lines(q["explanation"] or "", 70), 1)
            ws.row_dimensions[r].height = min(15 * lines + 6, 520)
            r += 1
    else:
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
        ws.cell(r, 1, "本知识点暂无匹配 PDF 考题。")
        style_cell(ws.cell(r, 1), size=10, color="808080")
        r += 1
    # ---- Udemy practice-test wrong answers ----
    if uitems:
        r += 1
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
        ws.cell(r, 1, f"Udemy 练习错题（Practice Exam 1 · 答错，共 {len(uitems)} 题）")
        style_cell(ws.cell(r, 1), bold=True, size=12, color=C_TITLE, fill="FBE4D5")
        ws.row_dimensions[r].height = 22
        r += 1
        low2 = [q["number"] for q, c in uitems if c == "low"]
        if low2:
            ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
            ws.cell(r, 1, "注：Q" + "、Q".join(str(n) for n in low2) +
                    " 为低置信度匹配（知识库暂无该服务/概念的独立条目），仅供参考。")
            style_cell(ws.cell(r, 1), size=9, color="7F7F7F", border=False)
            r += 1
        for i, h in enumerate(["题号", "题目与选项（英文原文，✔=正确选项，✘=你的错选）",
                               "你的选择 → 正确答案", "考点解析（英文原文）"], 1):
            c = ws.cell(r, i, h)
            style_cell(c, bold=True, color="FFFFFF", fill="C55A11", align="center")
        ws.row_dimensions[r].height = 22
        r += 1
        for q, conf in uitems:
            chosen = [o for o in q["options"] if o["kind"] == "user" or "Your selection is correct" in o["mark"]]
            correct = [o for o in q["options"] if o["kind"] == "correct"]
            body = q["question"]
            if q["options"]:
                body += "\n\n" + "\n".join(
                    ("✔ " if o["kind"] == "correct" else ("✘ " if o["kind"] == "user" else "· ")) + o["text"]
                    for o in q["options"])
            if chosen:
                ans = "你的选择：\n" + "\n".join("- " + o["text"] for o in chosen)
            else:
                ans = "你的选择：（未作答）"
            ans += "\n\n正确答案：\n" + "\n".join("- " + o["text"] for o in correct)
            def uniq(seq):
                out, seen = [], set()
                for o in seq:
                    t = (o["explanation"] or "").strip()
                    if t and t not in seen:
                        seen.add(t)
                        out.append(t)
                return out
            parts = []
            ce = uniq(correct)
            we = uniq([o for o in chosen if o["kind"] != "correct"])
            if ce:
                parts.append("正确答案解析：\n" + "\n\n".join(ce))
            if we:
                parts.append("你的错选解析：\n" + "\n\n".join(we))
            expl = "\n\n".join(parts)
            ws.cell(r, 1, f"Q{q['number']}")
            ws.cell(r, 2, body)
            ws.cell(r, 3, ans)
            ws.cell(r, 4, expl or "（原题未提供解析）")
            for c in range(1, 5):
                style_cell(ws.cell(r, c), size=10, align="center" if c == 1 else "left")
            lines = max(est_lines(body, 80), est_lines(ans, 70), est_lines(expl or "", 70), 1)
            ws.row_dimensions[r].height = min(15 * lines + 6, 560)
            r += 1
    return ws

def main():
    os.makedirs(OUTDIR, exist_ok=True)
    src_wb = openpyxl.load_workbook(SRC)
    for sheet in SHEETS:
        src = src_wb[sheet]
        out = openpyxl.Workbook()
        if sheet in NOSPLIT:
            ws = out.active
            for i, row in enumerate(src.iter_rows(values_only=True), 1):
                for j, v in enumerate(row, 1):
                    if v is not None:
                        ws.cell(i, j, v)
            make_nav(ws, out)
            out.save(os.path.join(OUTDIR, f"{sheet}.xlsx"))
            continue
        out.remove(out.active)
        rows = list(src.iter_rows(values_only=True))
        header = [str(c).strip() if c is not None else "" for c in rows[0]]
        group_cols = [c for c in GROUP_COLS if c in header]
        entries = []
        used = set()
        for i, row in enumerate(rows[1:], start=2):
            fields = {}
            for h, v in zip(header, row):
                if h and v is not None and str(v).strip() != "":
                    fields[h] = str(v).strip()
            if not fields:
                continue
            title = (fields.get("AWS服务/技术") or fields.get("对比主题") or fields.get("概念/算法")
                     or fields.get("重点主题") or fields.get("资料名称/说明") or fields.get("资料类别") or f"第{i}行")
            base = sanitize(f"{len(entries)+1:02d}_{title}")
            name = base
            n = 2
            while name in used:
                name = sanitize(f"{len(entries)+1:02d}_{title}_{n}")
                n += 1
            used.add(name)
            entries.append({"idx": len(entries) + 1, "row": i, "header": header, "fields": fields,
                            "title": title, "sheet_name": name})
        counts = {}
        ucounts = {}
        for e in entries:
            counts[(sheet, e["row"])] = len(by_row.get((sheet, e["row"]), []))
            ucounts[(sheet, e["row"])] = len(udemy_by_row.get((sheet, e["row"]), []))
        make_catalog(out, sheet, entries, group_cols, counts, ucounts)
        for e in entries:
            make_row_sheet(out, e, group_cols, by_row.get((sheet, e["row"]), []),
                           udemy_by_row.get((sheet, e["row"]), []))
        out.save(os.path.join(OUTDIR, f"{sheet}.xlsx"))
        print("saved", sheet, len(entries), "row sheets")

if __name__ == "__main__":
    main()
