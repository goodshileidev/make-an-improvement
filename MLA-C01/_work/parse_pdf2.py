import sys, re, json, fitz

def page_lines(page):
    lines = []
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
            text = "".join(parts).rstrip()
            if text.strip():
                lines.append({"y": l["bbox"][1], "x": l["bbox"][0], "text": text.strip()})
    lines.sort(key=lambda t: (round(t["y"], 1), t["x"]))
    return lines

def group_paragraphs(lines):
    paras = []
    for l in lines:
        if paras and abs(l["y"] - paras[-1][-1]["y"]) < 8 and l["x"] <= 70:
            paras[-1].append(l)
        else:
            paras.append([l])
    return [" ".join(x["text"] for x in p) for p in paras]

def main(path, out):
    doc = fitz.open(path)
    all_lines = []
    for pno, page in enumerate(doc, 1):
        for l in page_lines(page):
            l["page"] = pno
            all_lines.append(l)
    starts = [i for i, l in enumerate(all_lines) if re.match(r"^QUESTION \d+$", l["text"])]
    qs = []
    for qi, st in enumerate(starts):
        en = starts[qi + 1] if qi + 1 < len(starts) else len(all_lines)
        seg = all_lines[st:en]
        num = int(seg[0]["text"].split()[1])
        paras = group_paragraphs(seg[1:])
        paras = [p for p in paras if p not in ("Exam A", "Section: (none)", "Explanation/Reference:")]
        tag = ""
        if paras and paras[0] in ("HOTSPOT", "DRAG AND DROP", "DRAG DROP", "CASE STUDY"):
            tag = paras.pop(0)
        is_case = bool(paras and paras[0].lower() == "case study")
        if is_case:
            paras.pop(0)
        # indices
        def find(prefix_or_exact, exact=False):
            for i, p in enumerate(paras):
                if (p == prefix_or_exact) if exact else p.startswith(prefix_or_exact):
                    return i
            return None
        ai = find("Correct Answer")
        hi = find("Hot Area:", exact=True)
        ei = find("Explanation")
        qend = min([i for i in (ai, hi, ei, len(paras)) if i is not None])
        qparas = paras[:qend]
        # options: first paragraph matching letter option
        opt_start = None
        for i, p in enumerate(qparas):
            if re.match(r"^[A-H]\.\s", p):
                opt_start = i
                break
        stem_paras, opts = (qparas[:opt_start], []) if opt_start is not None else (qparas, [])
        if opt_start is not None:
            for p in qparas[opt_start:]:
                if re.match(r"^[A-H]\.\s", p):
                    opts.append(p)
                elif opts:
                    opts[-1] += " " + p
                else:
                    stem_paras.append(p)
        answer = ""
        if ai is not None:
            answer = re.sub(r"^Correct Answer:\s*", "", paras[ai]).strip()
        expl = ""
        if ei is not None:
            e = [p for p in paras[ei + 1:] if p != "Explanation:"]
            expl = "\n".join(e)
        qs.append({
            "number": num, "tag": tag, "case_study": is_case,
            "question": "\n".join(stem_paras), "options": opts,
            "answer": answer, "explanation": expl,
            "page": seg[0]["page"],
        })
    qs.sort(key=lambda q: q["number"])
    json.dump(qs, open(out, "w"), ensure_ascii=False, indent=1)
    print("count", len(qs))
    print("no answer", [q["number"] for q in qs if not q["answer"]])
    print("no expl", [q["number"] for q in qs if not q["explanation"]])
    print("option counts", {n: sum(1 for q in qs if len(q["options"]) == n) for n in {len(q["options"]) for q in qs}})
    print("no options", [q["number"] for q in qs if not q["options"]])
    print("answers", {a: sum(1 for q in qs if q["answer"] == a) for a in {q["answer"] for q in qs}})

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
