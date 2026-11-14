import sys, re, json, fitz

WATERMARK_FONTS = ("KaiTi",)

def page_lines(page):
    lines = []
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 0:
            continue
        for l in b["lines"]:
            if tuple(round(v, 2) for v in l["dir"]) != (1.0, 0.0):
                continue
            spans = [s for s in l["spans"] if not any(f in s["font"] for f in WATERMARK_FONTS) and s["color"] != 0xF10F0F]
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
                lines.append((l["bbox"][1], l["bbox"][0], text))
    lines.sort(key=lambda t: (round(t[0], 1), t[1]))
    return lines

def main(path):
    doc = fitz.open(path)
    all_lines = []
    for pno, page in enumerate(doc, 1):
        for y, x, text in page_lines(page):
            all_lines.append({"page": pno, "y": y, "x": x, "text": text})
    # merge lines that are page-break continuations is handled at text level
    qstart = [i for i, l in enumerate(all_lines) if re.match(r"^QUESTION \d+\s*$", l["text"])]
    questions = []
    for qi, start in enumerate(qstart):
        end = qstart[qi + 1] if qi + 1 < len(qstart) else len(all_lines)
        seg = all_lines[start:end]
        num = int(re.match(r"QUESTION (\d+)", seg[0]["text"]).group(1))
        # drop repeated running headers/footers
        body = [l for l in seg[1:] if l["text"].strip() not in ("Exam A",)]
        # detect question type tag
        tag = ""
        if body and body[0]["text"].strip() in ("HOTSPOT", "DRAG AND DROP", "DRAG DROP", "CASE STUDY"):
            tag = body[0]["text"].strip()
            body = body[1:]
        # locate answer / explanation
        ans_i = next((i for i, l in enumerate(body) if l["text"].startswith("Correct Answer")), None)
        expl_i = next((i for i, l in enumerate(body) if l["text"].startswith("Explanation")), None)
        # end of question section: first of Hot Area / Correct Answer
        q_end = ans_i if ans_i is not None else len(body)
        hot_i = next((i for i, l in enumerate(body[:q_end]) if l["text"].strip() == "Hot Area:"), None)
        if hot_i is not None:
            q_end = hot_i
        q_part = body[:q_end]
        # options: lines indented (x > 70)
        opt_idx = [i for i, l in enumerate(q_part) if l["x"] > 70 and l["text"].strip()]
        if opt_idx and all(i >= opt_idx[0] for i in opt_idx):
            first_opt = opt_idx[0]
            stem = q_part[:first_opt]
            opts = [l["text"].strip() for l in q_part[first_opt:] if l["text"].strip()]
        else:
            stem, opts = q_part, []
        # stem: drop leading 'Case Study' marker line
        if stem and stem[0]["text"].strip() == "Case Study":
            stem = stem[1:]
        stem_text = " ".join(l["text"].strip() for l in stem)
        answer = ""
        if ans_i is not None:
            answer = re.sub(r"^Correct Answer:\s*", "", body[ans_i]["text"]).strip()
        expl = ""
        if expl_i is not None:
            ex_lines = body[expl_i + 1:]
            ex_lines = [l for l in ex_lines if l["text"].strip() not in ("Section: (none)", "Explanation/Reference:", "Explanation:")]
            expl = "\n".join(l["text"].strip() for l in ex_lines if l["text"].strip())
        questions.append({
            "number": num, "tag": tag, "is_hotspot": "HOTSPOT" in tag or hot_i is not None,
            "question": stem_text, "options": opts, "answer": answer, "explanation": expl,
            "pages": sorted({l["page"] for l in seg}),
        })
    questions.sort(key=lambda q: q["number"])
    json.dump(questions, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
    print("parsed", len(questions))
    nums = [q["number"] for q in questions]
    print("first/last", nums[0], nums[-1], "missing", sorted(set(range(1, max(nums)+1)) - set(nums))[:20])
    print("no answer:", [q["number"] for q in questions if not q["answer"]][:30])
    print("no explanation:", [q["number"] for q in questions if not q["explanation"]][:30])
    print("no options:", [q["number"] for q in questions if not q["options"]][:30])
    print("tags:", {t: sum(1 for q in questions if q["tag"] == t) for t in {q["tag"] for q in questions}})

if __name__ == "__main__":
    main(sys.argv[1])
