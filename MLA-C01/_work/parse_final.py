import sys, re, json, fitz

def page_lines(page):
    out = []
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 0:
            continue
        for l in b["lines"]:
            if tuple(round(v, 2) for v in l["dir"]) != (1.0, 0.0):
                continue
            spans = [s for s in l["spans"] if "KaiTi" not in s["font"] and s["color"] != 0xF10F0F]
            if not spans:
                continue
            parts, prev_end = [], None
            for s in spans:
                if prev_end is not None and s["bbox"][0] - prev_end > 2.5:
                    parts.append("  ")
                parts.append(s["text"])
                prev_end = s["bbox"][2]
            t = "".join(parts).strip()
            if t:
                out.append({"y": l["bbox"][1], "x": l["bbox"][0], "x1": l["bbox"][2], "text": t})
    out.sort(key=lambda t: (round(t["y"], 1), t["x"]))
    return out

def make_paras(lines):
    paras = []
    for l in lines:
        mergeable = (paras and abs(l["y"] - paras[-1][-1]["y"]) < 16 and l["page"] == paras[-1][-1]["page"]
                     and paras[-1][-1]["x1"] > 465
                     and not re.match(r"^([A-H]\.\s|[•●]\s?)", l["text"]))
        if mergeable:
            paras[-1].append(l)
        else:
            paras.append([l])
    res = []
    for p in paras:
        text = " ".join(x["text"] for x in p)
        text = re.sub(r"^Section: \(none\)\s*", "", text)
        text = re.sub(r"\s*Section: \(none\)$", "", text)
        if text.strip() and text.strip() not in ("Exam A", "Explanation/Reference:"):
            res.append({"text": text.strip(), "indent": p[0]["x"] > 70})
    return res

OVERRIDES = {
    9: {
        "question": "An ML engineer is working on an ML model to predict the prices of similarly sized homes. The model will base predictions on several features The ML engineer will use the following feature engineering techniques to estimate the prices of the homes:\nSelect the correct feature engineering techniques for the following list of features. Each feature engineering technique should be selected one time or not at all. (HOTSPOT)",
        "options": ["Feature splitting", "Logarithmic transformation", "One-hot encoding", "Standardized distribution"],
    },
    199: {
        "options": [
            "Invoke Amazon SageMaker Pipelines to run all steps required for model training and deployment.",
            "Create a pipeline in AWS CodePipeline. Build and test containers in AWS CodeBuild.",
            "Create a Git source code repository.",
        ]
    },
    231: {
        "options": ["Amazon CloudWatch alarms", "Amazon CloudWatch metrics", "Amazon S3 bucket", "Amazon SageMaker Clarify"]
    },
    269: {
        "options": [
            "Create a new endpoint that includes the production model and the shadow model.",
            "Create a shadow test.",
            "Open the Amazon SageMaker Model Monitoring dashboard to access the production model and shadow model analytics.",
            "Update the existing endpoint with a shadow variant. Pick a suitable duration. Start the shadow test.",
            "Use the SageMaker AI shadow testing dashboard to analyze the performance differences between the variants.",
        ]
    },
}

def main(path, out):
    doc = fitz.open(path)
    lines = []
    for pno, page in enumerate(doc, 1):
        for l in page_lines(page):
            l["page"] = pno
            lines.append(l)
    starts = [i for i, l in enumerate(lines) if re.match(r"^QUESTION \d+$", l["text"])]
    qs = []
    for qi, st in enumerate(starts):
        en = starts[qi + 1] if qi + 1 < len(starts) else len(lines)
        seg = lines[st:en]
        num = int(seg[0]["text"].split()[1])
        paras = make_paras(seg[1:])
        tag = ""
        if paras and paras[0]["text"].upper() in ("HOTSPOT", "DRAG AND DROP", "DRAG DROP", "CASE STUDY"):
            tag = paras.pop(0)["text"].upper()
        is_case = (paras and paras[0]["text"].lower() == "case study") or tag == "CASE STUDY"
        if paras and paras[0]["text"].lower() == "case study":
            paras.pop(0)
        def idx(pred):
            for i, p in enumerate(paras):
                if pred(p["text"]):
                    return i
            return None
        ai = idx(lambda t: t.startswith("Correct Answer"))
        hi = idx(lambda t: t == "Hot Area:")
        ei = idx(lambda t: t.startswith("Explanation"))
        qend = min([i for i in (ai, hi, ei, len(paras)) if i is not None])
        qparas = paras[:qend]
        opt_start = None
        for i, p in enumerate(qparas):
            if re.match(r"^([A-H]\.\s|[•●]\s?)", p["text"]):
                opt_start = i
                break
        is_hotspot = tag in ("HOTSPOT",) or hi is not None
        if opt_start is None and is_hotspot:
            # unlettered indented option list
            ind = [i for i, p in enumerate(qparas) if p["indent"]]
            if ind:
                opt_start = ind[0]
        stem, opts = (qparas[:opt_start], []) if opt_start is not None else (qparas, [])
        if opt_start is not None:
            for p in qparas[opt_start:]:
                if re.match(r"^([A-H]\.\s|[•●]\s?)", p["text"]) or (is_hotspot and p["indent"]):
                    opts.append(p["text"])
                elif opts:
                    opts[-1] += " " + p["text"]
                else:
                    stem.append(p["text"])
        answer = ""
        if ai is not None:
            a = paras[ai]["text"]
            a = re.sub(r"^Correct Answer:\s*", "", a)
            a = re.sub(r"\s*Section: \(none\).*$", "", a).strip()
            if a.upper().startswith("SECTION:"):
                a = ""
            answer = a
        expl = ""
        if ei is not None:
            ep = paras[ei]["text"]
            ep = re.sub(r"^Explanation:?\s*", "", ep)
            rest = [ep] if ep else []
            rest += [p["text"] for p in paras[ei + 1:]]
            expl = "\n".join(x for x in rest if x.strip())
        if num in OVERRIDES:
            o = OVERRIDES[num]
            qtext = o.get("question", "\n".join(x["text"] for x in stem))
            opts = o.get("options", opts)
            qs.append({
                "number": num, "tag": tag, "case_study": is_case,
                "question": qtext, "options": opts, "answer": answer,
                "explanation": expl, "page": seg[0]["page"],
            })
            continue
        qs.append({
            "number": num, "tag": tag, "case_study": is_case,
            "question": "\n".join(p["text"] if isinstance(p, str) else p["text"] for p in stem),
            "options": opts, "answer": answer, "explanation": expl, "page": seg[0]["page"],
        })
    qs.sort(key=lambda q: q["number"])
    json.dump(qs, open(out, "w"), ensure_ascii=False, indent=1)
    print("count", len(qs))
    print("no answer", [q["number"] for q in qs if not q["answer"]])
    print("opt counts", {n: sum(1 for q in qs if len(q["options"]) == n) for n in {len(q["options"]) for q in qs}})
    print("answers", {a: sum(1 for q in qs if q["answer"] == a) for a in {q["answer"] for q in qs}})
    print("hotspot", sum(1 for q in qs if q["tag"]), [q["number"] for q in qs if q["tag"]])
    print("case", [q["number"] for q in qs if q["case_study"]])

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
