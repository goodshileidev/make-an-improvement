"""把题库 PDF 解析为题目 JSON（题号、题干、选项、答案、解析）。

用法：python -I parse_qbank.py <pdf> <格式> <输出.json>
格式：dop_en / dop_cn / sap_en / sap_cn
需要 PyMuPDF（fitz）。按页面坐标重排文字行，过滤店铺水印（楷体/宋体彩色字、白色隐藏字）。
"""
import sys, re, json
import fitz

PDF, FMT, OUT = sys.argv[1:4]

FORMATS = {
    "dop_en": dict(q=r"^QUESTION\s+(\d+)\s*$", ans=r"^Correct Answer:\s*([A-F](?:[A-F,\s]*[A-F])?)\b",
                   exp=r"^Explanation/Reference:\s*(.*)$", drop=[r"^Section:"]),
    "dop_cn": dict(q=r"^问题\s*[：:]?\s*(\d+)\s*$", ans=r"^正确答案\s*[：:]\s*([A-F](?:[A-F,，、\s]*[A-F])?)",
                   exp=r"^解释/参考[：:]\s*(.*)$", drop=[r"^部分[：:]"]),
    "sap_en": dict(q=r"^Question No\s*:\s*(\d+)(?:\s+([A-Z][A-Z ]+))?\s*$", ans=r"^Answer:\s*([A-F](?:[A-F,\s]*[A-F])?)\b",
                   exp=r"^Explanation:\s*(.*)$", drop=[]),
    "sap_cn": dict(q=r"^(?:问题编?号\s*[：:]?|Question No\s*:)\s*(\d+)\s*$", ans=r"^答案\s*[：:]\s*([A-F](?:[A-F,，、\s]*[A-F])?)",
                   exp=r"^解释[：:]\s*(.*)$", drop=[]),
}
F = FORMATS[FMT]
RE_Q, RE_A, RE_E = re.compile(F["q"]), re.compile(F["ans"]), re.compile(F["exp"])
RE_DROP = [re.compile(p) for p in F["drop"]]
CJK = re.compile(r"[⺀-鿿＀-￯]")


def is_watermark(span):
    t = span["text"]
    if "店铺" in t or "s@lm@n" in t:
        return True
    if span["color"] == 0xFFFFFF:
        return True
    font = span["font"]
    if font.startswith("KaiTi") or (font.startswith("SimSun") and span["color"] != 0):
        return True
    return False


def page_lines(page):
    out = []
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 0:
            continue
        for l in b["lines"]:
            if tuple(round(v, 2) for v in l["dir"]) != (1.0, 0.0):
                continue
            spans = [s for s in l["spans"] if not is_watermark(s)]
            if not spans:
                continue
            parts, prev_end = [], None
            for s in spans:
                if prev_end is not None and s["bbox"][0] - prev_end > 2.5:
                    parts.append("  ")
                parts.append(s["text"])
                prev_end = s["bbox"][2]
            text = "".join(parts).rstrip()
            if text.strip():
                out.append((l["bbox"][1], l["bbox"][0], text))
    out.sort(key=lambda t: (round(t[0] / 2.0), t[1]))
    # 同一视觉行（y 接近）的多个片段合并
    merged = []
    for y, x, t in out:
        if merged and abs(merged[-1][0] - y) < 2.0:
            merged[-1] = (merged[-1][0], merged[-1][1], merged[-1][2] + "  " + t.strip())
        else:
            merged.append((y, x, t))
    return [t for _, _, t in merged]


def join_lines(lines):
    """把 PDF 折行合并成段落：上一行以句末标点结尾才保留换行。"""
    buf = ""
    for ln in lines:
        s = ln.strip()
        if not s:
            continue
        if not buf:
            buf = s
        elif re.search(r"[.?!。？！:：)）]$", buf) and not re.search(r"\b(e\.g|i\.e|etc)\.$", buf):
            buf += "\n" + s
        elif CJK.search(buf[-1]) or CJK.search(s[0]):
            buf += s
        else:
            buf += " " + s
    return re.sub(r"[ \t]{2,}", " ", buf).strip()


def split_options(text):
    """在拼好的题目文本中按 A、B、C… 顺序切出选项（选项须在行首或前有 2 个以上空格）。"""
    pos, starts = 0, []
    for letter in "ABCDEFGH":
        m = re.compile(r"(?:^|\n|[ \t]{2,}|(?<=[。；]))" + letter + r"[\.．、][ \t]?").search(text, pos)
        if not m:
            if letter == "A":
                continue
            break
        starts.append((letter, m.start(), m.end()))
        pos = m.end()
    if starts and starts[0][0] != "A":
        # A 标记缺失：先找机翻成「答：」的行，否则取最后一个问句之后的文字为 A
        b0 = starts[0][1]
        ma = list(re.finditer(r"(?:^|\n)答[：:]\s?", text[:b0]))
        if ma:
            starts.insert(0, ("A", ma[-1].start(), ma[-1].end()))
        else:
            mq = list(re.finditer(r"[？?）)]\s*\n", text[:b0]))
            if mq:
                starts.insert(0, ("A", mq[-1].end() - 1, mq[-1].end()))
    if len(starts) < 2:
        return text, []
    stem = text[: starts[0][1]]
    opts = []
    for i, (letter, s, e) in enumerate(starts):
        end = starts[i + 1][1] if i + 1 < len(starts) else len(text)
        body = join_lines(text[e:end].split("\n"))
        opts.append(f"{letter}. " + (body or "（选项为图片，PDF 未提供文字）"))
    return stem, opts


doc = fitz.open(PDF)
lines = []
for page in doc:
    lines.extend(page_lines(page))

# 机翻版个别题号没译，写成英文「Question No : 12」且紧贴在上一行末尾：拆成独立的一行，后面的正文另起一行
if FMT == "sap_cn":
    split = []
    for ln in lines:
        m = re.search(r"Question No\s*:\s*\d+", ln)
        if m and ln[: m.start()].strip():
            split += [ln[: m.start()], m.group(0), ln[m.end():]]
        elif m:
            split += [m.group(0), ln[m.end():]]
        else:
            split.append(ln)
    lines = [l for l in split if l.strip()]

questions, cur = [], None
for ln in lines:
    s = ln.strip()
    m = RE_Q.match(s)
    if m:
        if cur:
            questions.append(cur)
        tag = m.group(2).strip() if m.lastindex and m.lastindex >= 2 and m.group(2) else ""
        cur = {"number": int(m.group(1)), "tag": tag, "body": [], "answer": "", "exp": [], "state": "body"}
        continue
    if cur is None:
        continue
    if any(r.match(s) for r in RE_DROP):
        continue
    m = RE_A.match(s)
    if m and cur["state"] == "body":
        cur["answer"] = "".join(sorted(set(re.findall(r"[A-F]", m.group(1)))))
        cur["state"] = "after_answer"
        continue
    m = RE_E.match(s)
    if m and cur["state"] in ("after_answer", "body"):
        cur["state"] = "exp"
        if m.group(1).strip():
            cur["exp"].append(m.group(1))
        continue
    if cur["state"] == "body":
        cur["body"].append(ln)
    elif cur["state"] == "exp":
        cur["exp"].append(ln)
if cur:
    questions.append(cur)

# 有的版式把解析排在下一题题号之前（SAP 英文：题号在页面上方但正文后出现），这里不做跨题移动，只做校验。
result, problems = [], []
for q in questions:
    raw = "\n".join(l.strip() for l in q["body"] if l.strip())
    stem, opts = split_options(raw)
    stem = join_lines(stem.split("\n"))
    exp = join_lines([l for l in q["exp"] if not re.fullmatch(r"=+", l.strip())])
    if q["tag"] and not opts:
        stem = join_lines(raw.split("\n"))
    item = {"number": q["number"], "tag": q["tag"], "question": stem, "options": opts,
            "answer": q["answer"], "explanation": exp}
    letters = {o[0] for o in opts}
    if q["tag"]:
        pass
    elif not q["answer"]:
        problems.append(f"Q{q['number']}: no answer")
    elif not set(q["answer"]) <= letters:
        problems.append(f"Q{q['number']}: answer {q['answer']} not in options {''.join(sorted(letters))}")
    if len(opts) < 2:
        problems.append(f"Q{q['number']}: options={len(opts)}")
    if len(stem) < 40:
        problems.append(f"Q{q['number']}: short stem {stem[:30]!r}")
    result.append(item)

nums = [q["number"] for q in result]
dups = sorted({n for n in nums if nums.count(n) > 1})
missing = sorted(set(range(1, max(nums) + 1)) - set(nums)) if nums else []
json.dump(result, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{FMT}: questions={len(result)} max={max(nums) if nums else 0} dups={dups[:10]} missing={missing[:20]}"
      f" with_exp={sum(1 for q in result if q['explanation'])} problems={len(problems)}")
for p in problems[:25]:
    print("  ", p)
