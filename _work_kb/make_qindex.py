"""生成 题目-考点索引.xlsx（全部考题 + 知识点高频统计），并给 README 追加题库说明。

用法：python make_qindex.py <qbank_bundle.json> <拆分目录> <证书名>
需在 split_generic.py 之后运行（从拆分文件的「目录」读取知识点工作表名，用于超链接跳转）。
"""
import sys, json, os, math
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.hyperlink import Hyperlink

BUNDLE, SPLIT, CERT = sys.argv[1], sys.argv[2], sys.argv[3]
qb = json.load(open(BUNDLE, encoding="utf-8"))
FONT = "Arial"
thin = Side(style="thin", color="BFBFBF")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
C_TITLE, C_HEAD = "1F3864", "2F5496"
CONF_CN = {"high": "高", "medium": "中", "low": "低"}
CONF_FILL = {"high": "E2EFDA", "medium": "FFF2CC", "low": "FCE4D6"}


def cjk_units(s):
    return sum(2 if ord(ch) > 0x2E80 else 1 for ch in str(s))


def est_lines(text, width):
    return sum(max(1, math.ceil(cjk_units(p) / width)) for p in str(text or "").split("\n"))


def style(c, bold=False, size=10, color="000000", fill=None, align="left", border=True, underline=None):
    c.font = Font(name=FONT, bold=bold, size=size, color=color, underline=underline)
    c.alignment = Alignment(wrap_text=True, vertical="top", horizontal=align)
    if fill:
        c.fill = PatternFill("solid", fgColor=fill)
    if border:
        c.border = BORDER


# 知识点工作表名：读拆分文件的目录（C 列，从第 5 行起，顺序即知识点行号）
sheet_names = {}
for sheet in qb["sheets"]:
    wb = openpyxl.load_workbook(os.path.join(SPLIT, f"{sheet}.xlsx"), read_only=True)
    cat = wb["目录"]
    for i, row in enumerate(cat.iter_rows(min_row=5, values_only=True), 1):
        if row[2]:
            sheet_names[(sheet, i)] = row[2]
    wb.close()

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "题目-考点索引"
heads = ["题号", "题型", "正确答案", "题目与选项（英文原文）", "题目与选项（中文译文）", "解析",
         "知识库文件", "知识点（点击跳转）", "匹配置信度", "知识库缺口（低置信时）"]
widths = [11, 11, 9, 64, 52, 52, 20, 30, 10, 28]
for i, w in enumerate(widths, 1):
    ws.column_dimensions[get_column_letter(i)].width = w
ws.sheet_view.showGridLines = False
ws.merge_cells("A1:J1")
ws["A1"] = f"{CERT} · {qb['total']} 题 → 知识点索引（自动匹配，供参考）"
style(ws["A1"], bold=True, size=14, color=C_TITLE, border=False)
ws.row_dimensions[1].height = 24
ws.merge_cells("A2:J2")
conf = {k: sum(1 for r in qb["index"] if r["confidence"] == k) for k in CONF_CN}
ws["A2"] = (f"来源：{qb['source']}。置信度：高 {conf['high']} / 中 {conf['medium']} / 低 {conf['low']}。"
            "点击「知识点」列可打开对应拆分文件并跳到该知识点工作表；用表头筛选按文件、知识点、题型、置信度查看。")
style(ws["A2"], size=9, color="7F7F7F", border=False)
ws.row_dimensions[2].height = 30
for i, h in enumerate(heads, 1):
    style(ws.cell(3, i, h), bold=True, color="FFFFFF", fill=C_HEAD, align="center")
ws.row_dimensions[3].height = 20
r = 4
for q in qb["index"]:
    name = sheet_names.get((q["sheet"], q["row"]), q["concept"])
    vals = [q.get("label") or q["number"], q["type"], q["answer"], q["en"], q["cn"], q["explanation"],
            q["sheet"], name, CONF_CN[q["confidence"]], q.get("gap", "")]
    for i, v in enumerate(vals, 1):
        style(ws.cell(r, i, v), size=10, align="center" if i in (1, 2, 3, 9) else "left")
    link = ws.cell(r, 8)
    link.hyperlink = Hyperlink(ref=link.coordinate, target=f"{q['sheet']}.xlsx", location=f"'{name}'!A1")
    style(link, size=10, color="0563C1", underline="single")
    ws.cell(r, 9).fill = PatternFill("solid", fgColor=CONF_FILL[q["confidence"]])
    lines = max(est_lines(q["en"], 66), est_lines(q["cn"], 54))
    ws.row_dimensions[r].height = min(14 * lines + 6, 220)
    r += 1
ws.freeze_panes = "D4"
ws.auto_filter.ref = f"A3:J{r - 1}"

# 第二张表：按知识点统计（高频考点）
st = wb.create_sheet("知识点考题统计")
heads2 = ["排名", "知识库文件", "知识点（点击跳转）", "考题数", "高置信", "中置信", "低置信", "题号"]
widths2 = [7, 22, 40, 9, 9, 9, 9, 70]
for i, w in enumerate(widths2, 1):
    st.column_dimensions[get_column_letter(i)].width = w
st.sheet_view.showGridLines = False
st.merge_cells("A1:H1")
st["A1"] = f"{CERT} · 知识点考题统计（按考题数降序，题多的知识点优先复习）"
style(st["A1"], bold=True, size=14, color=C_TITLE, border=False)
st.row_dimensions[1].height = 24
for i, h in enumerate(heads2, 1):
    style(st.cell(2, i, h), bold=True, color="FFFFFF", fill=C_HEAD, align="center")
stats = []
for (sheet, row), name in sheet_names.items():
    qs = qb["items"].get(sheet, {}).get(str(row), [])
    stats.append((len(qs), sheet, row, name, qs))
stats.sort(key=lambda t: (-t[0], t[1], t[2]))
for rank, (n, sheet, row, name, qs) in enumerate(stats, 1):
    rr = rank + 2
    vals = [rank, sheet, name, n,
            sum(1 for q in qs if q["confidence"] == "high"),
            sum(1 for q in qs if q["confidence"] == "medium"),
            sum(1 for q in qs if q["confidence"] == "low"),
            "、".join(q.get("label") or f"Q{q['number']}" for q in qs) or "—"]
    for i, v in enumerate(vals, 1):
        style(st.cell(rr, i, v), size=10, align="left" if i in (2, 3, 8) else "center")
    link = st.cell(rr, 3)
    link.hyperlink = Hyperlink(ref=link.coordinate, target=f"{sheet}.xlsx", location=f"'{name}'!A1")
    style(link, size=10, color="0563C1", underline="single")
    st.row_dimensions[rr].height = max(15 * est_lines(vals[7], 70), 18)
st.freeze_panes = "A3"
st.auto_filter.ref = f"A2:H{len(stats) + 2}"

out = os.path.join(SPLIT, "题目-考点索引.xlsx")
wb.save(out)
zero = sum(1 for s in stats if s[0] == 0)
print(f"wrote {out}: {qb['total']} 题；知识点 {len(stats)} 个，其中 {zero} 个无考题；最高频：" +
      "、".join(f"{s[3]}({s[0]})" for s in stats[:5]))

# README 追加题库说明
lines = ["", "题库考题（按 MLA-C01 方式匹配）", "-" * 28,
         f"1. 来源：{qb['source']}，共 {qb['total']} 题；中英文按题号对齐（同号题答案一致已校验）。",
         "2. 每题按「正确答案 + 解析所依赖的 AWS 服务/概念」匹配到最接近的一个知识点，写入该知识点工作表底部的",
         "   「相关考题与考点」：题号/题型、题目与选项（英文原文）、正确答案、题目与选项（中文译文）、解析。",
         "3. 各领域文件的 `目录` 增加「题库考题数」列。",
         f"4. 置信度：高 {conf['high']} / 中 {conf['medium']} / 低 {conf['low']}。低置信表示知识库暂无该服务/概念的独立条目，",
         "   已归入最接近的考点，并在题目区注明缺口；中文为机器翻译题库，个别题有缺漏，以英文原文为准。",
         "5. `题目-考点索引.xlsx`：全部考题总表（可筛选、可点击跳转），另含「知识点考题统计」高频考点排名。"]
c02 = qb.get("c02")
if c02:
    lines += [
        f"6. SAP-C02 529 题（ExamTopics 版，中英）按题干相似度与上述题库去重：{c02['overlap']} 题与已有题目相同，",
        "   不重复收录，只在原题解析末尾注明「SAP-C02 题库第 N 题」和社区投票分布，题型列标「≈C02 #N」；",
        f"   其中 {c02['disputes']} 题的社区投票多数与本题答案不同，标「⚠争议」，请结合解析判断。",
        f"7. 其余 {c02['unique']} 题为新增，题号记为「C02-Qn」，题型列标「SAP-C02 补充」。该 PDF 给出的答案与社区投票",
        "   经常不一致（在重复题上，带解析的 C03 答案与社区投票一致的比例约 92%，与 PDF 答案一致的仅约一半），",
        "   因此新增题的答案取社区投票最高的选项，PDF 原答案写在解析栏；部分题的选项在原 PDF 中是图片，已注明。"]
for readme in (os.path.join(SPLIT, "README.txt"), os.path.join(os.path.dirname(os.path.abspath(SPLIT)), "README.txt")):
    if os.path.exists(readme):
        txt = open(readme, encoding="utf-8").read().rstrip("\n").split("\n")
        # 插在「生成日期」之前
        tail = [l for l in txt[-2:] if l.startswith("生成日期")]
        body = txt[:-1] if tail else txt
        open(readme, "w", encoding="utf-8").write("\n".join(body + lines + [""] + tail) + "\n")
