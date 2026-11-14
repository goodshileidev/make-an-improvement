import sys, json, re, math, collections

rows = json.load(open(sys.argv[1]))
qs = json.load(open(sys.argv[2]))
OUT = sys.argv[3]

MATCH_SHEETS = {"01_数据准备", "02_模型开发", "03_部署与编排", "04_监控与安全", "06_ML基础"}
cands = [r for r in rows if r["sheet"] in MATCH_SHEETS]

STOP = set("""a an the of to in on for and or with by is are be as at from that this these those it its
which what how when where who whom whose can could should would will must may might not no only all any
each other such than then there their they them we you your our company company's using use used uses
aws amazon machine learning ml model models data
""".split())

TOKEN = re.compile(r"[A-Za-z][A-Za-z0-9\-\.]{2,}")
def toks(text):
    return {t.lower().strip(".-") for t in TOKEN.findall(text or "") if t.lower() not in STOP and len(t) > 2}

# include multiword phrases from service names
PHRASES = []
for r in cands:
    name = r["fields"].get("英文名称") or r["title"]
    PHRASES.append((r, name.lower()))

docs = {}
for r in cands:
    text = " ".join(r["fields"].values()) + " " + r["title"]
    docs[id(r)] = toks(text) | toks(r["title"])
df = collections.Counter()
for r in cands:
    for t in docs[id(r)]:
        df[t] += 1
N = len(cands)
idf = {t: math.log((N + 1) / (c + 1)) + 1 for t, c in df.items()}

def question_text(q):
    parts = [q["question"]]
    parts += q["options"]
    core = q["explanation"]
    return "\n".join(parts), core

def score_row(r, qtoks, coretoks, qtext_l, phrases):
    doc = docs[id(r)]
    s = sum(idf.get(t, 1.0) for t in qtoks & doc)
    sc = sum(idf.get(t, 1.0) for t in coretoks & doc) * 2.0
    # phrase boost
    pb = 0.0
    for ph in phrases:
        if len(ph) >= 4 and ph in qtext_l:
            pb += 6.0
    return s + sc + pb

def match(q):
    qtext, core = question_text(q)
    qt = toks(qtext)
    ct = toks(core)
    # correct option tokens strongly weighted: add to core
    letters = re.findall(r"[A-H]", q["answer"] or "")
    if letters:
        for i, o in enumerate(q["options"]):
            L = chr(ord("A") + i)
            if L in letters:
                ct |= toks(o) | toks(o)
    qtext_l = qtext.lower()
    phrase_cache = {}
    scores = []
    for r in cands:
        phrases = phrase_cache.setdefault(id(r), [r["fields"].get("英文名称", "").lower(), r["title"].lower()])
        scores.append((score_row(r, qt, ct, qtext_l, phrases), r))
    scores.sort(key=lambda x: -x[0])
    return scores

res = []
for q in qs:
    s = match(q)
    top = s[0]
    margin = top[0] - (s[1][0] if len(s) > 1 else 0)
    res.append({"q": q["number"], "sheet": top[1]["sheet"], "row": top[1]["row"], "title": top[1]["title"],
                "score": round(top[0], 1), "margin": round(margin, 1),
                "alt": [(round(sc, 1), r["title"]) for sc, r in s[1:4]]})
json.dump(res, open(OUT, "w"), ensure_ascii=False, indent=1)

cnt = collections.Counter((r["sheet"], r["title"]) for r in res)
print("questions", len(res), "rows used", len(cnt))
print("score stats", min(r["score"] for r in res), max(r["score"] for r in res))
print("low margin (<3):", sum(1 for r in res if r["margin"] < 3))
for (sh, t), c in cnt.most_common(20):
    print(c, sh, t)
