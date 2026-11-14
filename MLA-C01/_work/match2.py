import sys, json, re, math, collections

rows = json.load(open(sys.argv[1]))
qs = json.load(open(sys.argv[2]))
OUT = sys.argv[3]

MATCH_SHEETS = {"01_数据准备", "02_模型开发", "03_部署与编排", "04_监控与安全", "06_ML基础"}
cands = [r for r in rows if r["sheet"] in MATCH_SHEETS]

STOP = set("""a an the of to in on for and or with by is are be as at from that this these those it its which
what how when where who can could should would will must may might not no only all any each other such than
then there their they them we you your our using use used uses aws amazon machine learning ml model models data
company company's""".split())
TOKEN = re.compile(r"[A-Za-z][A-Za-z0-9\-\.]{2,}")
def toks(text):
    return {t.lower().strip(".-") for t in TOKEN.findall(text or "") if t.lower() not in STOP and len(t) > 2}

def aliases(r):
    out = set()
    for key in ("英文名称", "AWS服务/技术"):
        v = r["fields"].get(key)
        if v:
            out.add(v.lower().strip())
    title = r["title"].lower().strip()
    pref = ["amazon ", "aws ", "amazon sageMaker ".lower()]
    base = title
    for p in ("amazon ", "aws "):
        if base.startswith(p):
            base = base[len(p):]
    if base != title and len(base) >= 3 and not base.startswith("sageMaker"):
        out.add(base)
    out.add(title)
    return {a for a in out if len(a) >= 3 and not a.startswith("amazon sageMaker")}

ALIASES = {id(r): sorted(aliases(r), key=len, reverse=True) for r in cands}
docs = {id(r): toks(" ".join(r["fields"].values()) + " " + r["title"]) for r in cands}
df = collections.Counter()
for r in cands:
    for t in docs[id(r)]:
        df[t] += 1
N = len(cands)
idf = {t: math.log((N + 1) / (c + 1)) + 1 for t, c in df.items()}

def phrase_hits(text, alias):
    return text.count(alias)

def match(q):
    qtext = q["question"] + "\n" + "\n".join(q["options"])
    letters = re.findall(r"[A-H]", q["answer"] or "")
    correct = " ".join(o for i, o in enumerate(q["options"]) if chr(65 + i) in letters)
    expl = q["explanation"]
    ql, cl, el = qtext.lower(), correct.lower(), expl.lower()
    qt = toks(qtext) | toks(expl) | toks(correct)
    ct = toks(correct)
    scores = []
    for r in cands:
        sc = 0.0
        for a in ALIASES[id(r)]:
            sc += 12.0 * phrase_hits(cl, a)
            sc += 4.0 * phrase_hits(el, a)
            sc += 1.0 * phrase_hits(ql, a)
        doc = docs[id(r)]
        sc += 0.5 * sum(idf.get(t, 1.0) for t in qt & doc)
        sc += 1.0 * sum(idf.get(t, 1.0) for t in ct & doc)
        scores.append((sc, r))
    scores.sort(key=lambda x: -x[0])
    return scores

res = []
for q in qs:
    s = match(q)
    letters = re.findall(r"[A-H]", q["answer"] or "")
    correct = " ".join(o for i, o in enumerate(q["options"]) if chr(65 + i) in letters)
    res.append({"q": q["number"], "sheet": s[0][1]["sheet"], "row": s[0][1]["row"], "title": s[0][1]["title"],
                "score": round(s[0][0], 1), "margin": round(s[0][0] - s[1][0], 1) if len(s) > 1 else 0,
                "alt": [(round(x, 1), r["title"]) for x, r in s[1:4]], "correct": correct[:160]})
json.dump(res, open(OUT, "w"), ensure_ascii=False, indent=1)
cnt = collections.Counter((r["sheet"], r["title"]) for r in res)
print("rows used", len(cnt), "of", len(cands))
print("low margin(<4)", sum(1 for r in res if r["margin"] < 4))
for (sh, t), c in cnt.most_common(12):
    print(c, sh, t)
