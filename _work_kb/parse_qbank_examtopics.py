"""解析 ExamTopics 版式的中英对照题库 PDF（Topic 1 / Question #N … 主题 1 / 问题 #N …）。

用法：python -I parse_qbank_examtopics.py <中英.pdf> <输出目录> [英文单语.pdf 用于核对答案]
输出：<输出目录>/c02_questions_en.json、c02_questions_cn.json
每题：number、question、options、answer、votes（社区投票 [{"answer": "C", "pct": 65}, …]）、image（题目或选项依赖图片）
"""
import sys, re, json, os
import fitz

PDF, OUTDIR = sys.argv[1], sys.argv[2]
CHECK = sys.argv[3] if len(sys.argv) > 3 else None
LIG = {"¬": "fi", "®": "ffi", "¯": "ffl", "\xad": "fl", "\xa0": " "}  # 该 PDF 的连字编码：¬=fi ®=ffi ¯=ffl \xad=fl
CJK = re.compile(r"[⺀-鿿＀-￯]")


def fix(s):
    for a, b in LIG.items():
        s = s.replace(a, b)
    return s


def lines_of(path):
    out = []
    for page in fitz.open(path):
        for b in page.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                text = "".join(s["text"] for s in l["spans"]).rstrip()
                gray = all(s["color"] == 0xABABAB for s in l["spans"] if s["text"].strip())
                if text.strip():
                    out.append((fix(text), gray))
    return out


def join_lines(lines):
    buf = ""
    for s in (l.strip() for l in lines):
        if not s:
            continue
        if not buf:
            buf = s
        elif re.search(r"[.?!。？！:：)）]$", buf):
            buf += "\n" + s
        elif CJK.search(buf[-1]) or CJK.search(s[0]):
            buf += s
        else:
            buf += " " + s
    return re.sub(r"[ \t]{2,}", " ", buf).strip()


def split_options(lines):
    text = "\n".join(l.strip() for l in lines)
    pos, starts = 0, []
    for letter in "ABCDEFGH":
        m = re.compile(r"(?:^|\n)" + letter + r"\.[ \t]?").search(text, pos)
        if not m:
            break
        starts.append((letter, m.start(), m.end()))
        pos = m.end()
    if len(starts) < 2:
        return join_lines(text.split("\n")), []
    stem = join_lines(text[: starts[0][1]].split("\n"))
    opts = []
    for i, (letter, s, e) in enumerate(starts):
        end = starts[i + 1][1] if i + 1 < len(starts) else len(text)
        opts.append(f"{letter}. " + join_lines(text[e:end].split("\n")))
    return stem, opts


def parse(path):
    en, cn, cur, lang = {}, {}, None, None
    for text, gray in lines_of(path):
        s = text.strip()
        if s in ("Topic 1", "主题 1"):
            continue
        m = re.match(r"^Question #(\d+)$", s)
        if m:
            cur, lang = {"number": int(m.group(1)), "body": [], "answer": "", "votes": [], "state": "body"}, "en"
            en[cur["number"]] = cur
            continue
        m = re.match(r"^问题 ?#(\d+)$", s)
        if m:
            cur, lang = {"number": int(m.group(1)), "body": [], "answer": "", "votes": [], "state": "body"}, "cn"
            cn[cur["number"]] = cur
            continue
        if cur is None:
            continue
        m = re.match(r"^(?:Correct Answer:|正确答案[：:])\s*([A-H]+)", s)
        if m and cur["state"] == "body":
            cur["answer"] = "".join(sorted(set(m.group(1))))
            cur["state"] = "after"
            continue
        if s in ("Community vote distribution", "社区投票分布"):
            cur["state"] = "votes"
            continue
        if cur["state"] == "body":
            cur["body"].append(s)
        elif cur["state"] == "votes" and lang == "en":
            m = re.match(r"^([A-H]+) \((\d+)%\)$", s)
            if m and m.group(1) not in [v["answer"] for v in cur["votes"]]:
                cur["votes"].append({"answer": m.group(1), "pct": int(m.group(2))})
    return en, cn


def finish(d):
    out, problems = [], []
    for n in sorted(d):
        q = d[n]
        stem, opts = split_options(q["body"])
        image = bool(re.search(r"(following|below|shown|exhibit)[^.?!\n]{0,40}:\s*$", stem, re.I) or
                     any(re.search(r"(following|如下|以下内容)[^\n]{0,20}[:：]\s*$", o, re.I) for o in opts) or
                     re.search(r"(以下内容|如下所示)[：:]\s*$", stem))
        m = re.search(r"\((?:Choose|Select) (two|three|four)\.?\)|（选择(两|三|四)", stem, re.I)
        need = {"two": 2, "three": 3, "four": 4, "两": 2, "三": 3, "四": 4}.get((m.group(1) or m.group(2)).lower()) if m else 1
        item = {"number": n, "tag": "", "question": stem, "options": opts, "answer": q["answer"],
                "explanation": "", "votes": q["votes"], "image": image,
                "need": need, "count_mismatch": len(q["answer"]) != need}
        if not q["answer"] or not set(q["answer"]) <= {o[0] for o in opts}:
            problems.append(f"Q{n}: answer {q['answer']!r} options {''.join(o[0] for o in opts)!r}")
        out.append(item)
    return out, problems


def clean_votes(items):
    """投票条标签会漏到下一题：合计超过 100% 时，先剔除与上一题相同的条目，再按「选几项」过滤，最后按顺序累计到 100% 为止。"""
    prev, fixed = [], 0
    for q in items:
        raw, votes = list(q["votes"]), list(q["votes"])
        if sum(v["pct"] for v in votes) > 102:
            fixed += 1
            votes = [v for v in votes if v not in prev] or votes
            if sum(v["pct"] for v in votes) > 102:
                fit = [v for v in votes if len(v["answer"]) == q["need"]]
                votes = fit or votes
            kept, total = [], 0
            for v in votes:
                if total + v["pct"] <= 102:
                    kept.append(v)
                    total += v["pct"]
            votes = kept
        q["votes"], prev = votes, raw
    return fixed


en, cn = parse(PDF)
en_l, p_en = finish(en)
print("投票去污染：", clean_votes(en_l), "题")
cn_l, p_cn = finish(cn)
os.makedirs(OUTDIR, exist_ok=True)
json.dump(en_l, open(os.path.join(OUTDIR, "c02_questions_en.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(cn_l, open(os.path.join(OUTDIR, "c02_questions_cn.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
agree = sum(1 for q in en_l if q["votes"] and q["votes"][0]["answer"] == q["answer"])
voted = sum(1 for q in en_l if q["votes"])
print(f"EN {len(en_l)} 题（问题 {len(p_en)}），CN {len(cn_l)} 题（问题 {len(p_cn)}）；"
      f"有投票 {voted}，给出答案=投票第一 {agree}；含图片 {sum(q['image'] for q in en_l)}；"
      f"答案个数与选几项不符 {sum(q['count_mismatch'] for q in en_l)}")
for p in (p_en + ["CN " + x for x in p_cn])[:20]:
    print("  ", p)
cnd = {q["number"]: q for q in cn_l}
mis = [q["number"] for q in en_l if q["number"] in cnd and cnd[q["number"]]["answer"] != q["answer"]]
print("中英答案不一致：", mis[:20])
if CHECK:
    en2, _ = parse(CHECK)
    diff = [n for n in en if n in en2 and en[n]["answer"] != en2[n]["answer"]]
    print(f"与单语版核对：单语 {len(en2)} 题，答案不同 {diff[:20]}")
