import sys, json, re
from bs4 import BeautifulSoup

path, out = sys.argv[1], sys.argv[2]
soup = BeautifulSoup(open(path, encoding="utf-8", errors="replace").read(), "lxml")
blocks = soup.select("div.result-pane--question-result-pane--sIcOh")
qs = []
for b in blocks:
    status = b.find(attrs={"data-purpose": "question-result-header-status-label"})
    title = b.find(attrs={"data-purpose": "question-result-header-status-icon"})
    # question number from header
    header = b.select_one(".result-pane--pane-title--f-2kd")
    num = None
    if header:
        m = re.search(r"Question\s+(\d+)", header.get_text(" ", strip=True))
        num = int(m.group(1)) if m else None
    # question stem: first rich-text viewer inside header
    stem_div = b.select_one(".result-pane--question-header--pTUOx [data-purpose='safely-set-inner-html:rich-text-viewer:html']")
    stem = stem_div.get_text(" ", strip=True) if stem_div else ""
    options = []
    for ans in b.find_all(attrs={"data-purpose": "answer-body"}):
        container = ans
        for _ in range(4):
            container = container.parent
            if container is None:
                break
            label = container.find(attrs={"data-purpose": "answer-result-header-user-label"})
            if label is not None:
                break
        mark = label.get_text(" ", strip=True) if label is not None else ""
        text = ans.get_text(" ", strip=True)
        # explanation: rich-text sibling after answer body within same option container
        expl = ""
        if container is not None:
            views = container.find_all(attrs={"data-purpose": "safely-set-inner-html:rich-text-viewer:html"})
            texts = [v.get_text(" ", strip=True) for v in views]
            texts = [t for t in texts if t and t != text]
            expl = texts[-1] if texts else ""
        options.append({"text": text, "mark": mark, "explanation": expl})
    dom = b.find(attrs={"data-purpose": "domain-pane"})
    domain = ""
    if dom:
        d = dom.get_text(" ", strip=True)
        domain = re.sub(r"^Domain\s*", "", d).strip()
    qs.append({"number": num, "status": status.get_text(strip=True) if status else "",
               "question": stem, "options": options, "domain": domain})
qs.sort(key=lambda q: q["number"] or 0)
json.dump(qs, open(out, "w"), ensure_ascii=False, indent=1)
from collections import Counter
print("questions", len(qs), Counter(q["status"] for q in qs))
print("domains", Counter(q["domain"] for q in qs))
print("no stem", [q["number"] for q in qs if not q["question"]])
print("no options", [q["number"] for q in qs if not q["options"]])
print("incorrect", [q["number"] for q in qs if q["status"].lower() == "incorrect"])
