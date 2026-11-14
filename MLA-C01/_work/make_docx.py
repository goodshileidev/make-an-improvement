import sys, json, datetime
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

QFILE, OUT = sys.argv[1], sys.argv[2]
qs = json.load(open(QFILE))
qs.sort(key=lambda q: q["number"])

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
for attr in ("left_margin", "right_margin"):
    setattr(sec, attr, Cm(2.2))
sec.top_margin, sec.bottom_margin = Cm(2.0), Cm(2.0)

normal = doc.styles["Normal"]
normal.font.name = "Arial"
normal.font.size = Pt(10.5)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), "PingFang SC")
normal.paragraph_format.space_after = Pt(4)
normal.paragraph_format.line_spacing = 1.15

def style_heading(name, size, color, space_before, space_after):
    st = doc.styles[name]
    st.font.name = "Arial"
    st.font.size = Pt(size)
    st.font.bold = True
    st.font.color.rgb = RGBColor.from_string(color)
    st.paragraph_format.space_before = Pt(space_before)
    st.paragraph_format.space_after = Pt(space_after)
    st.paragraph_format.keep_with_next = True
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "PingFang SC")

style_heading("Heading 1", 15, "1F3864", 18, 6)
style_heading("Heading 2", 11.5, "2F5496", 8, 3)

def add_bottom_border(paragraph, color="BFBFBF", size=6):
    pPr = paragraph._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(size))
    bottom.set(qn("w:space"), "6")
    bottom.set(qn("w:color"), color)
    pbdr.append(bottom)
    pPr.append(pbdr)

def add_page_number_footer(section):
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    for el, attrs, text in (
        ("w:fldChar", {"w:fldCharType": "begin"}, None),
        ("w:instrText", {"xml:space": "preserve"}, " PAGE "),
        ("w:fldChar", {"w:fldCharType": "end"}, None),
    ):
        e = OxmlElement(el)
        for k, v in attrs.items():
            e.set(qn(k) if k != "xml:space" else qn("xml:space"), v)
        if text:
            e.text = text
        run._r.append(e)

# ---- Title page ----
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run("AWS Certified Machine Learning Engineer – Associate")
r.font.size = Pt(22); r.font.bold = True; r.font.color.rgb = RGBColor.from_string("1F3864")
t2 = doc.add_paragraph(); t2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t2.add_run("MLA-C01")
r.font.size = Pt(40); r.font.bold = True; r.font.color.rgb = RGBColor.from_string("2F5496")
t3 = doc.add_paragraph(); t3.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t3.add_run("270 Practice Questions  ·  Answers & Explanations")
r.font.size = Pt(15); r.font.color.rgb = RGBColor.from_string("404040")
doc.add_paragraph()
meta = doc.add_paragraph(); meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = meta.add_run(f"Converted from the PDF question bank · {len(qs)} questions\n"
                 f"Generated {datetime.date.today().isoformat()}")
r.font.size = Pt(10); r.font.color.rgb = RGBColor.from_string("808080")
doc.add_page_break()

for i, q in enumerate(qs):
    p = doc.add_heading(level=1)
    run = p.add_run(f"Question {q['number']}")
    if q.get("case_study") or q.get("tag") in ("CASE STUDY", "HOTSPOT"):
        badge = "Case Study" if (q.get("case_study") or q.get("tag") == "CASE STUDY") else "Hotspot"
        r2 = p.add_run(f"    {badge}")
        r2.font.size = Pt(9)
        r2.font.bold = False
        r2.font.color.rgb = RGBColor.from_string("7F7F7F")
        r2.font.italic = True
    for para in q["question"].split("\n"):
        if para.strip():
            doc.add_paragraph(para.strip())
    if q["options"]:
        for opt in q["options"]:
            op = doc.add_paragraph()
            op.paragraph_format.left_indent = Cm(0.5)
            op.paragraph_format.space_after = Pt(2)
            op.add_run(opt)
    ans = q["answer"] if q["answer"] else "See explanation (hotspot / drag-and-drop item)"
    pa = doc.add_paragraph()
    pa.paragraph_format.space_before = Pt(6)
    r = pa.add_run("Correct Answer:  ")
    r.font.bold = True
    r.font.color.rgb = RGBColor.from_string("C00000")
    r2 = pa.add_run(ans)
    r2.font.bold = True
    if q["explanation"]:
        doc.add_heading("Explanation", level=2)
        for para in q["explanation"].split("\n"):
            if para.strip():
                doc.add_paragraph(para.strip())
    tail = doc.add_paragraph()
    tail.paragraph_format.space_after = Pt(10)
    add_bottom_border(tail)

add_page_number_footer(sec)
doc.core_properties.title = "AWS MLA-C01 270 Practice Questions"
doc.core_properties.subject = "AWS Certified Machine Learning Engineer - Associate"
doc.core_properties.comments = "Converted from 'AWS MLA-C01 270题 英文.pdf'"
doc.save(OUT)
print("saved", OUT, "questions", len(qs), "paragraphs", len(doc.paragraphs))
