import sys, json, re
from bs4 import BeautifulSoup

path, out = sys.argv[1], sys.argv[2]
soup = BeautifulSoup(open(path, encoding="utf-8", errors="replace").read(), "lxml")
blocks = soup.select("div.result-pane--question-result-pane--sIcOh")
qs = []
for b in blocks:
    status = b.find(attrs={"data-purpose": "question-result-header-status-label"})
    header = b.select_one(".result-pane--pane-title--f-2kd")
    m = re.search(r"Question\s+(\d+)", header.get_text(" ", strip=True)) if header else None
    num = int(m.group(1)) if m else None
    stem_div = b.select_one(".result-pane--question-header--pTUOx [data-purpose='safely-set-inner-html:rich-text-viewer:html']")
    stem = stem_div.get_text(" ", strip=True) if stem_div else ""
    options = []
    for ans in b.find_all(attrs={"data-purpose": "answer-body"}):
        pane = ans.parent
        while pane is not None and "result-pane--answer-result-pane" not in " ".join(pane.get("class", [])):
            pane = pane.parent
        if pane is None:
            pane = ans.parent
            while pane is not None and "answer-result-pane" not in " ".join(pane.get("class", [])):
                pane = pane.parent
        label = pane.find(attrs={"data-purpose": "answer-result-header-user-label"}) if pane else None
        mark = label.get_text(" ", strip=True) if label else ""
        text = ans.get_text(" ", strip=True)
        expl = ""
        if pane is not None:
            node = pane.find(id="question-explanation")
            if node is None:
                fb = pane.select_one("[class*='answer-feedback']")
                node = fb.select_one("[data-purpose='safely-set-inner-html:rich-text-viewer:html']") if fb else None
            if node is not None:
                paras = [p.get_text(" ", strip=True) for p in node.find_all("p")]
                expl = "\n".join(t for t in paras if t) or node.get_text(" ", strip=True)
        cls = " ".join(ans.parent.get("class", []))
        kind = "correct" if "answer-correct" in cls else ("user" if "answer-incorrect" in cls else "")
        options.append({"text": text, "mark": mark, "kind": kind, "explanation": expl})
    dom = b.find(attrs={"data-purpose": "domain-pane"})
    domain = re.sub(r"^Domain\s*", "", dom.get_text(" ", strip=True)).strip() if dom else ""
    qs.append({"number": num, "status": status.get_text(strip=True) if status else "",
               "question": stem, "options": options, "domain": domain})
qs.sort(key=lambda q: q["number"] or 0)
json.dump(qs, open(out, "w"), ensure_ascii=False, indent=1)
from collections import Counter
print("questions", len(qs), Counter(q["status"] for q in qs))
print("statuses", Counter(q["status"] for q in qs))
print("no correct", [q["number"] for q in qs if not any(o["kind"] == "correct" for o in q["options"])])
print("no user", [q["number"] for q in qs if not any(o["kind"] == "user" for o in q["options"])])
print("multi-correct", [(q["number"], sum(o["kind"] == "correct" for o in q["options"])) for q in qs if sum(o["kind"] == "correct" for o in q["options"]) > 1][:10])
