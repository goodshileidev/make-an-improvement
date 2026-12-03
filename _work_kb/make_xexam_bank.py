"""把解析好的题库转成 xexam（take-exam）可导入的六列格式 .xlsx。

用法：python make_xexam_bank.py <spec.json> <work目录> <输出.xlsx> [--exclude 174,175]
work 目录需含 questions_en.json、questions_cn.json、qbank_bundle.json（题目→知识点匹配）。

六列格式（以英文为准）：A 英文题目+选项，B 中文题目+选项，C 日文（不提供），
D 【Answer】+【Explanation】，E 【答案】+【解析】，F 日文（不提供）。
- 按知识库领域分工作表；每张表第一行是表头（C 列带假名、E 列带答案标题，xexam 据此识别六列格式，
  该行本身因 A 列只有一行且 D 列无答案标题而被当作表头跳过）。
- 题干第一行保留原题号（Question N / 问题 N），与站上 MLA-C01 题库写法一致。
- 答案后括号内写「考点：知识点」，xexam 会显示为答案卡片上的「备注」。
- 中文选项字母与英文对不上的题，B/E 列留空（站上该题的中文按钮为灰色），以英文为准。
"""
import sys, json, os, re
import openpyxl
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qbank_answer import pick_answer, top_vote  # noqa: E402
from openpyxl.styles import Font, Alignment, PatternFill

args = sys.argv[1:]
exclude = set()
if "--exclude" in args:
    i = args.index("--exclude")
    exclude = {int(x) for x in args[i + 1].split(",") if x}
    del args[i:i + 2]
C02 = "--c02" in args  # 生成 SAP-C02 补充题库（只含与主题库不重复的题，答案取社区投票最高项）
if C02:
    args.remove("--c02")
SPEC, WORK, OUT = args
spec = json.load(open(SPEC, encoding="utf-8"))
en = {q["number"]: q for q in json.load(open(os.path.join(WORK, "questions_en.json"), encoding="utf-8"))}
cn = {q["number"]: q for q in json.load(open(os.path.join(WORK, "questions_cn.json"), encoding="utf-8"))}
bundle = json.load(open(os.path.join(WORK, "qbank_bundle.json"), encoding="utf-8"))
where = {r["number"]: (r["sheet"], r["row"]) for r in bundle["index"] if r.get("source", "main") == "main"}
where_c02 = {r["number"]: (r["sheet"], r["row"]) for r in bundle["index"] if r.get("source") == "c02"}


def jload(name, default):
    path = os.path.join(WORK, name)
    return json.load(open(path, encoding="utf-8")) if os.path.exists(path) else default


c02_en = {q["number"]: q for q in jload("c02_questions_en.json", [])}
c02_cn = {q["number"]: q for q in jload("c02_questions_cn.json", [])}
c02_refs = {}
for k, v in jload("c02_overlap.json", {"overlap": {}})["overlap"].items():
    c02_refs.setdefault(v["c03"], []).append(int(k))
if C02:  # 换成补充题库：题目、中文、知识点都来自 C02
    en = {n: dict(c02_en[n], answer=pick_answer(c02_en[n])[0]) for n in where_c02}
    cn, where = c02_cn, where_c02


def vote_str(q, sep):
    return sep.join(f"{v['answer']} {v['pct']}%" for v in sorted(q["votes"], key=lambda v: -v["pct"]))


def extra_notes(n, q):
    """答案备注里的补充信息：(英文, 中文)。"""
    if C02:
        src = c02_en[n]
        en_s, zh_s = f"community vote: {vote_str(src, ', ')}", f"社区投票：{vote_str(src, '、')}"
        if src["answer"] != q["answer"]:
            en_s += f"; PDF answer: {', '.join(src['answer'])}"
            zh_s += f"；PDF 原答案 {'、'.join(src['answer'])}"
        return ("; " + en_s, "；" + zh_s) if src["votes"] else ("", "")
    en_s = zh_s = ""
    for r2 in sorted(c02_refs.get(n, []))[:1]:
        q2 = c02_en[r2]
        tv = top_vote(q2)
        if not tv:
            continue
        en_s += f"; SAP-C02 Q{r2} community vote: {vote_str(q2, ', ')}"
        zh_s += f"；SAP-C02 第{r2}题社区投票：{vote_str(q2, '、')}"
        alt = pick_answer(q2)[0]
        if alt != q["answer"]:
            en_s += f"; disputed, community majority {', '.join(alt)}"
            zh_s += f"；有争议，社区多数选 {'、'.join(alt)}"
    return en_s, zh_s
kp = {(ks["sheet"], i): r for ks in spec["knowledge_sheets"] for i, r in enumerate(ks["rows"], 1)}

HEADER = ["Question (English)", "题目（中文）", "日本語の問題（なし）",
          "Answer and explanation (English)", "【答案】与解析（中文）", "日本語の答えと解説（なし）"]


def clean(s):
    """正文里的【】会被 xexam 当成小节标题，换成方括号；去掉多余空白。"""
    s = (s or "").replace("【", "[").replace("】", "]")
    s = re.sub(r"[ \t]+", " ", s)
    return re.sub(r"\n{3,}", "\n\n", s).strip()


def no_paren(s):
    return re.sub(r"[()（）]", " ", s).strip()


def opt_line(o):
    letter, body = o[0], o[2:].strip() if o[1:2] == "." else o[1:].strip()
    return f"{letter}. " + clean(body).replace("\n", " ")


def letters(q):
    return [o[0] for o in q["options"]]


def fmt_answer(a):
    return ", ".join(a)


stats = {"rows": 0, "no_cn": 0, "cn_misaligned": 0, "excluded": sorted(exclude), "skipped": []}
sheets = {}
for n in sorted(en):
    q = en[n]
    if n in exclude:
        continue
    if len(q["options"]) < 2 or not q["answer"] or not set(q["answer"]) <= set(letters(q)):
        stats["skipped"].append(n)
        continue
    if any("选项为图片" in o for o in q["options"]) or q.get("image"):
        stats["skipped"].append(n)
        continue
    sheet, row = where[n]
    k = kp[(sheet, row)]
    prefix_en, prefix_zh = ("SAP-C02 Question", "SAP-C02 问题") if C02 else ("Question", "问题")
    note_en, note_zh = extra_notes(n, q)
    a_col = f"{prefix_en} {n}\n{clean(q['question'])}\n" + "\n".join(opt_line(o) for o in q["options"])
    d_col = f"【Answer】{fmt_answer(q['answer'])} (KB: {no_paren(k['en'])}{no_paren(note_en)})"
    if q.get("explanation"):
        d_col += "\n【Explanation】" + clean(q["explanation"])
    c = cn.get(n)
    b_col = e_col = ""
    if not c:
        stats["no_cn"] += 1
    else:
        if letters(c) != letters(q):
            stats["cn_misaligned"] += 1  # 中文选项缺字母（机翻丢了标记）：不放 B 列，解析照常放 E 列
        else:
            b_col = f"{prefix_zh} {n}\n{clean(c['question'])}\n" + "\n".join(opt_line(o) for o in c["options"])
        e_col = f"【答案】{fmt_answer(q['answer'])}（考点：{no_paren(k['concept'])}{no_paren(note_zh)}）"
        if c.get("explanation"):
            e_col += "\n【解析】" + clean(c["explanation"])
    sheets.setdefault(sheet, []).append([a_col, b_col, "", d_col, e_col, ""])
    stats["rows"] += 1

wb = openpyxl.Workbook()
wb.remove(wb.active)
order = [ks["sheet"] for ks in spec["knowledge_sheets"]]
for name in order:
    rows = sheets.get(name)
    if not rows:
        continue
    ws = wb.create_sheet(name[:31])
    for i, h in enumerate(HEADER, 1):
        c = ws.cell(1, i, h)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="2F5496")
    for r, vals in enumerate(rows, 2):
        for i, v in enumerate(vals, 1):
            cell = ws.cell(r, i, v)
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    for col, w in zip("ABCDEF", (70, 60, 14, 60, 60, 14)):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A2"
wb.save(OUT)
per_sheet = {s: len(v) for s, v in sheets.items()}
print(f"wrote {OUT}: {stats['rows']} 题；按工作表 {per_sheet}")
print(f"  中文缺 {stats['no_cn']} 题，中文选项对不上 {stats['cn_misaligned']} 题（B 列留空，E 列解析保留）；"
      f"排除 {stats['excluded']}；无法导入而跳过 {stats['skipped']}")
