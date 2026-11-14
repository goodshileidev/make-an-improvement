import sys, fitz, re

def clean_page(page):
    """Return list of (y, x, text) lines excluding watermark spans."""
    lines_out = []
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 0:
            continue
        for l in b["lines"]:
            if tuple(round(v, 2) for v in l["dir"]) != (1.0, 0.0):
                continue
            spans = []
            for s in l["spans"]:
                if "KaiTi" in s["font"] or s["color"] == 0xF10F0F:
                    continue
                spans.append(s)
            if not spans:
                continue
            # join spans preserving gaps
            parts = []
            prev_end = None
            for s in spans:
                if prev_end is not None and s["bbox"][0] - prev_end > 2.5:
                    parts.append("  ")
                parts.append(s["text"])
                prev_end = s["bbox"][2]
            text = "".join(parts).rstrip()
            if text.strip():
                lines_out.append((l["bbox"][1], l["bbox"][0], text))
    lines_out.sort(key=lambda t: (round(t[0], 1), t[1]))
    return lines_out

def main(path):
    doc = fitz.open(path)
    out = []
    for i, page in enumerate(doc, 1):
        lines = clean_page(page)
        out.append(f"\n[[PAGE {i}]]\n")
        prev_y = None
        for y, x, text in lines:
            if prev_y is not None and y - prev_y > 18:
                out.append("\n")
            out.append(text + "\n")
            prev_y = y
    sys.stdout.write("".join(out))

if __name__ == "__main__":
    main(sys.argv[1])
