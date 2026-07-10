#!/usr/bin/env python3
"""
Renders slide-content.md into workshop-slides.pptx with a real design system:
distinct layouts per slide "Type" (title, section, statement, cards, checklist,
content, terminal, diagram, ladder, grid), not one bullet template repeated 18
times. Regenerate after editing slide-content.md:

    pip3 install python-pptx   # one-time
    python3 build_slides.py

Output imports cleanly into Google Slides (File -> Import slides) or opens
directly in PowerPoint / Keynote / LibreOffice Impress.
"""
import re
import sys
import math
from pathlib import Path

try:
    from pptx import Presentation
    from pptx.util import Inches, Pt, Emu
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
    from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
    from pptx.oxml.ns import qn
except ImportError:
    print("python-pptx not installed. Run: pip3 install python-pptx")
    sys.exit(1)

HERE = Path(__file__).parent
SRC = HERE / "slide-content.md"
OUT = HERE / "workshop-slides.pptx"

# ---- palette (matches templates/report-template.html's light/dark tokens) ----
INK        = RGBColor(0x1A, 0x25, 0x28)
INK_SOFT   = RGBColor(0x4A, 0x5B, 0x5E)
GROUND     = RGBColor(0xF3, 0xF6, 0xF6)
SURFACE    = RGBColor(0xFF, 0xFF, 0xFF)
LINE       = RGBColor(0xD5, 0xDE, 0xDE)
ACCENT     = RGBColor(0x0E, 0x66, 0x68)
ACCENT_SOFT = RGBColor(0xE1, 0xEE, 0xED)
ACCENT_ON_DARK = RGBColor(0x53, 0xB8, 0xB0)
DARK_BG    = RGBColor(0x1A, 0x25, 0x28)
DARK_SOFT  = RGBColor(0x93, 0xA5, 0xA3)
TERM_BG    = RGBColor(0x0F, 0x15, 0x17)
TERM_TEXT  = RGBColor(0xDC, 0xE5, 0xE3)
TERM_MUTED = RGBColor(0x6B, 0x7C, 0x7A)

RUNG_COLORS = [
    (LINE, INK),                          # weakest, bottom
    (ACCENT_SOFT, INK),
    (RGBColor(0x8F, 0xC7, 0xC4), INK),
    (ACCENT, GROUND),                     # strongest, top
]

FONT_DISPLAY = "Georgia"
FONT_BODY = "Arial"
FONT_MONO = "Courier New"

SW, SH = Inches(13.333), Inches(7.5)

SLIDE_RE = re.compile(r"^## Slide (\d+): (.+)$")
TYPE_RE = re.compile(r"^Type:\s*(\w+)$")
EYEBROW_RE = re.compile(r"^Eyebrow:\s*(.+)$")


def parse_slides(text):
    slides = []
    current = None
    in_notes = False
    for line in text.splitlines():
        m = SLIDE_RE.match(line)
        if m:
            if current:
                slides.append(current)
            current = {"num": int(m.group(1)), "title": m.group(2).strip(),
                       "type": "content", "eyebrow": "", "bullets": [], "notes": []}
            in_notes = False
            continue
        if current is None:
            continue
        stripped = line.strip()
        tm = TYPE_RE.match(stripped)
        if tm and not in_notes:
            current["type"] = tm.group(1).strip().lower()
            continue
        em = EYEBROW_RE.match(stripped)
        if em and not in_notes:
            current["eyebrow"] = em.group(1).strip()
            continue
        if stripped == "Notes:":
            in_notes = True
            continue
        if in_notes:
            if stripped:
                current["notes"].append(stripped)
        elif stripped.startswith("- "):
            current["bullets"].append(stripped[2:].strip())
    if current:
        slides.append(current)
    return slides


def split_label(bullet):
    if ": " in bullet:
        label, desc = bullet.split(": ", 1)
        return label.strip(), desc.strip()
    return bullet.strip(), ""


# ---------------------------------------------------------------- low-level helpers

def set_letter_spacing(run, hundredths):
    rPr = run._r.get_or_add_rPr()
    rPr.set("spc", str(hundredths))


def set_alpha(run, pct):
    rPr = run._r.get_or_add_rPr()
    fill = rPr.find(qn("a:solidFill"))
    if fill is None:
        return
    srgb = fill.find(qn("a:srgbClr"))
    if srgb is None:
        return
    alpha_el = srgb.makeelement(qn("a:alpha"), {"val": str(int(pct * 1000))})
    srgb.append(alpha_el)


def set_bullet(paragraph, color, char="•", font=FONT_BODY, indent_in=0.28, marL_in=0.28):
    pPr = paragraph._p.get_or_add_pPr()
    for tag in ("a:buNone", "a:buChar", "a:buAutoNum", "a:buClr", "a:buFont", "a:buSzPct"):
        el = pPr.find(qn(tag))
        if el is not None:
            pPr.remove(el)
    pPr.set("marL", str(Emu(Inches(marL_in))))
    pPr.set("indent", str(-Emu(Inches(indent_in))))
    buClr = pPr.makeelement(qn("a:buClr"), {})
    srgb = pPr.makeelement(qn("a:srgbClr"), {"val": "%02X%02X%02X" % (color[0], color[1], color[2])})
    buClr.append(srgb)
    buFont = pPr.makeelement(qn("a:buFont"), {"typeface": font})
    buChar = pPr.makeelement(qn("a:buChar"), {"char": char})
    pPr.append(buClr)
    pPr.append(buFont)
    pPr.append(buChar)


def no_bullet(paragraph):
    pPr = paragraph._p.get_or_add_pPr()
    for tag in ("a:buChar", "a:buAutoNum"):
        el = pPr.find(qn(tag))
        if el is not None:
            pPr.remove(el)
    pPr.append(pPr.makeelement(qn("a:buNone"), {}))


def add_rect(slide, left, top, width, height, color, rounded=False):
    kind = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shape = slide.shapes.add_shape(kind, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    shape.shadow.inherit = False
    return shape


def add_bordered_rect(slide, left, top, width, height, fill_color, line_color, rounded=True, line_pt=1.0):
    kind = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shape = slide.shapes.add_shape(kind, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.color.rgb = line_color
    shape.line.width = Pt(line_pt)
    shape.shadow.inherit = False
    return shape


def add_triangle(slide, tip_x, center_y, size, color, point_right=True):
    tri = slide.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE, tip_x - size, center_y - size // 2, size, size)
    tri.rotation = 90 if point_right else 270
    tri.fill.solid()
    tri.fill.fore_color.rgb = color
    tri.line.fill.background()
    tri.shadow.inherit = False
    return tri


def add_text(slide, left, top, width, height, anchor=MSO_ANCHOR.TOP, align=PP_ALIGN.LEFT, wrap=True):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = wrap
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.paragraphs[0].alignment = align
    return box, tf


def run_in(tf_or_p, text, font=FONT_BODY, size=18, color=INK, bold=False, new_para=False):
    p = tf_or_p.add_paragraph() if new_para else tf_or_p.paragraphs[0]
    r = p.add_run()
    r.text = text
    r.font.name = font
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    return p, r


def add_connector(slide, x1, y1, x2, y2, color=ACCENT, weight_pt=2.0):
    conn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, x1, y1, x2, y2)
    conn.line.color.rgb = color
    conn.line.width = Pt(weight_pt)
    return conn


def footer(slide, page_num, total, on_dark=False):
    color = DARK_SOFT if on_dark else INK_SOFT
    _, tf = add_text(slide, Inches(0.55), Inches(7.08), Inches(6), Inches(0.35))
    _, r = run_in(tf, "AUDIT YOUR OWN AI USAGE", font=FONT_MONO, size=9, color=color)
    set_letter_spacing(r, 150)
    _, tf2 = add_text(slide, Inches(12.0), Inches(7.08), Inches(0.9), Inches(0.35), align=PP_ALIGN.RIGHT)
    run_in(tf2, f"{page_num:02d} / {total}", font=FONT_MONO, size=9, color=color)


def header_block(slide, eyebrow, title, left=Inches(0.9)):
    """Shared eyebrow + title + hairline for the 'light working slide' family."""
    add_rect(slide, Inches(0), Inches(0), Inches(0.22), SH, ACCENT)
    add_rect(slide, left, Inches(1.62), Inches(11.5), Pt(1.25), LINE)
    y = Inches(0.7)
    if eyebrow:
        _, tf = add_text(slide, left, y, Inches(10), Inches(0.4))
        _, r = run_in(tf, eyebrow, font=FONT_MONO, size=12, color=ACCENT, bold=True)
        set_letter_spacing(r, 200)
        y += Inches(0.42)
    _, tf = add_text(slide, left, y, Inches(11.0), Inches(0.9))
    run_in(tf, title, font=FONT_DISPLAY, size=30, color=INK, bold=True)


def new_slide(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])  # blank


# ---------------------------------------------------------------- layout builders

def build_title(prs, s, page_num, total):
    slide = new_slide(prs)
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = DARK_BG
    add_rect(slide, Inches(0), Inches(0), SW, Pt(4), ACCENT_ON_DARK)

    left = Inches(0.9)
    y = Inches(2.0)
    if s["eyebrow"]:
        _, tf = add_text(slide, left, y, Inches(10), Inches(0.5))
        _, r = run_in(tf, s["eyebrow"], font=FONT_MONO, size=15, color=ACCENT_ON_DARK, bold=True)
        set_letter_spacing(r, 250)
        y += Inches(0.6)

    _, tf = add_text(slide, left, y, Inches(11.5), Inches(1.6))
    run_in(tf, s["title"], font=FONT_DISPLAY, size=46, color=GROUND, bold=True)
    y += Inches(1.5)

    if s["bullets"]:
        _, tf = add_text(slide, left, y, Inches(10.5), Inches(0.8))
        run_in(tf, s["bullets"][0], font=FONT_BODY, size=19, color=DARK_SOFT)

    # bottom pipeline preview strip: EXTRACT -> ANALYZE -> SYNTHESIZE -> SYSTEMIZE
    stages = ["EXTRACT", "ANALYZE", "SYNTHESIZE", "SYSTEMIZE"]
    chip_w, chip_h, gap = Inches(2.35), Inches(0.55), Inches(0.35)
    total_w = chip_w * 4 + gap * 3
    x0 = (SW - total_w) // 2
    y0 = Inches(5.9)
    for i, label in enumerate(stages):
        x = x0 + i * (chip_w + gap)
        chip = add_bordered_rect(slide, x, y0, chip_w, chip_h, DARK_BG, ACCENT_ON_DARK, rounded=True, line_pt=1.25)
        tf = chip.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
        _, r = run_in(tf, label, font=FONT_MONO, size=11, color=ACCENT_ON_DARK, bold=True)
        set_letter_spacing(r, 120)
        if i < 3:
            mid_y = y0 + chip_h // 2
            add_triangle(slide, x + chip_w + gap - Inches(0.06), mid_y, Inches(0.16), ACCENT_ON_DARK)

    footer(slide, page_num, total, on_dark=True)
    if s["notes"]:
        slide.notes_slide.notes_text_frame.text = "\n".join(s["notes"])


def build_section(prs, s, page_num, total):
    slide = new_slide(prs)
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = DARK_BG
    add_rect(slide, Inches(0), Inches(0), SW, Pt(4), ACCENT_ON_DARK)

    digits = re.findall(r"\d", s["eyebrow"])
    if digits:
        numeral = "0" + digits[0]
        _, tf = add_text(slide, Inches(7.6), Inches(0.9), Inches(5.2), Inches(5.2), align=PP_ALIGN.RIGHT)
        _, r = run_in(tf, numeral, font=FONT_DISPLAY, size=260, color=ACCENT_ON_DARK, bold=True)
        set_alpha(r, 14)
    else:
        ring = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(9.0), Inches(1.6), Inches(3.6), Inches(3.6))
        ring.fill.background()
        ring.line.color.rgb = ACCENT_ON_DARK
        ring.line.width = Pt(3)
        ring.shadow.inherit = False
        for tag in ():
            pass
        set_alpha_line(ring, 18)

    left = Inches(0.9)
    y = Inches(2.5)
    if s["eyebrow"]:
        _, tf = add_text(slide, left, y, Inches(9), Inches(0.5))
        _, r = run_in(tf, s["eyebrow"], font=FONT_MONO, size=15, color=ACCENT_ON_DARK, bold=True)
        set_letter_spacing(r, 250)
        y += Inches(0.55)

    _, tf = add_text(slide, left, y, Inches(9.5), Inches(1.6))
    run_in(tf, s["title"], font=FONT_DISPLAY, size=40, color=GROUND, bold=True)
    y += Inches(1.3)

    if s["bullets"]:
        _, tf = add_text(slide, left, y, Inches(9.0), Inches(1.2))
        run_in(tf, s["bullets"][0], font=FONT_BODY, size=19, color=DARK_SOFT)

    footer(slide, page_num, total, on_dark=True)
    if s["notes"]:
        slide.notes_slide.notes_text_frame.text = "\n".join(s["notes"])


def set_alpha_line(shape, pct):
    ln = shape.line._get_or_add_ln()
    fill = ln.find(qn("a:solidFill"))
    if fill is None:
        return
    srgb = fill.find(qn("a:srgbClr"))
    if srgb is not None:
        srgb.append(srgb.makeelement(qn("a:alpha"), {"val": str(int(pct * 1000))}))


def build_statement(prs, s, page_num, total):
    slide = new_slide(prs)
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = SURFACE
    add_rect(slide, Inches(0), Inches(0), Inches(0.22), SH, ACCENT)

    left = Inches(0.9)
    y = Inches(0.75)
    if s["eyebrow"]:
        _, tf = add_text(slide, left, y, Inches(10), Inches(0.4))
        _, r = run_in(tf, s["eyebrow"], font=FONT_MONO, size=12, color=ACCENT, bold=True)
        set_letter_spacing(r, 200)

    card_w, card_h = Inches(10.8), Inches(2.6)
    card_x = left
    card_y = Inches(2.4)
    add_bordered_rect(slide, card_x, card_y, card_w, card_h, ACCENT_SOFT, LINE, rounded=True, line_pt=0.75)
    box = slide.shapes.add_textbox(card_x + Inches(0.55), card_y, card_w - Inches(1.1), card_h)
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = 0
    run_in(tf, s["bullets"][0] if s["bullets"] else "", font=FONT_DISPLAY, size=27, color=INK, bold=True)

    if len(s["bullets"]) > 1:
        _, tf2 = add_text(slide, left, card_y + card_h + Inches(0.35), Inches(10.5), Inches(0.8))
        run_in(tf2, s["bullets"][1], font=FONT_BODY, size=18, color=INK_SOFT)

    footer(slide, page_num, total, on_dark=False)
    if s["notes"]:
        slide.notes_slide.notes_text_frame.text = "\n".join(s["notes"])


def build_cards(prs, s, page_num, total):
    slide = new_slide(prs)
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = SURFACE
    header_block(slide, s["eyebrow"], s["title"])

    n = len(s["bullets"])
    gap = Inches(0.35)
    left0 = Inches(0.9)
    card_w = (Inches(11.5) - gap * (n - 1)) // n if n else Inches(3)
    card_y = Inches(2.15)
    card_h = Inches(4.1)

    for i, b in enumerate(s["bullets"]):
        label, desc = split_label(b)
        x = left0 + i * (card_w + gap)
        add_bordered_rect(slide, x, card_y, card_w, card_h, ACCENT_SOFT, LINE, rounded=True, line_pt=0.75)

        num = slide.shapes.add_shape(MSO_SHAPE.OVAL, x + Inches(0.35), card_y + Inches(0.35), Inches(0.55), Inches(0.55))
        num.fill.solid(); num.fill.fore_color.rgb = ACCENT
        num.line.fill.background(); num.shadow.inherit = False
        ntf = num.text_frame
        ntf.margin_left = ntf.margin_right = ntf.margin_top = ntf.margin_bottom = 0
        ntf.vertical_anchor = MSO_ANCHOR.MIDDLE
        ntf.paragraphs[0].alignment = PP_ALIGN.CENTER
        run_in(ntf, str(i + 1), font=FONT_MONO, size=18, color=GROUND, bold=True)

        _, tf = add_text(slide, x + Inches(0.35), card_y + Inches(1.15), card_w - Inches(0.7), Inches(0.9))
        run_in(tf, label, font=FONT_DISPLAY, size=18, color=INK, bold=True)

        _, tf2 = add_text(slide, x + Inches(0.35), card_y + Inches(2.05), card_w - Inches(0.7), Inches(1.9))
        run_in(tf2, desc, font=FONT_BODY, size=15, color=INK_SOFT)

    footer(slide, page_num, total, on_dark=False)
    if s["notes"]:
        slide.notes_slide.notes_text_frame.text = "\n".join(s["notes"])


def build_checklist(prs, s, page_num, total):
    slide = new_slide(prs)
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = SURFACE
    header_block(slide, s["eyebrow"], s["title"])

    left = Inches(0.9)
    y = Inches(2.2)
    row_h = Inches(1.0)
    for i, b in enumerate(s["bullets"]):
        label, desc = split_label(b)
        num = slide.shapes.add_shape(MSO_SHAPE.OVAL, left, y, Inches(0.42), Inches(0.42))
        num.fill.solid(); num.fill.fore_color.rgb = ACCENT
        num.line.fill.background(); num.shadow.inherit = False
        ntf = num.text_frame
        ntf.margin_left = ntf.margin_right = ntf.margin_top = ntf.margin_bottom = 0
        ntf.vertical_anchor = MSO_ANCHOR.MIDDLE
        ntf.paragraphs[0].alignment = PP_ALIGN.CENTER
        run_in(ntf, str(i + 1), font=FONT_MONO, size=14, color=GROUND, bold=True)

        _, tf = add_text(slide, left + Inches(0.65), y - Inches(0.03), Inches(10.6), row_h, anchor=MSO_ANCHOR.TOP)
        p, _ = run_in(tf, label, font=FONT_BODY, size=19, color=INK, bold=True)
        if desc:
            run_in(tf, "  " + desc, font=FONT_BODY, size=17, color=INK_SOFT)
        y += row_h

    footer(slide, page_num, total, on_dark=False)
    if s["notes"]:
        slide.notes_slide.notes_text_frame.text = "\n".join(s["notes"])


def build_content(prs, s, page_num, total):
    slide = new_slide(prs)
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = SURFACE
    header_block(slide, s["eyebrow"], s["title"])

    left = Inches(0.9)
    _, tf = add_text(slide, left, Inches(2.15), Inches(11.0), Inches(4.5))
    for i, b in enumerate(s["bullets"]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(18)
        r = p.add_run()
        r.text = b
        r.font.name = FONT_BODY
        r.font.size = Pt(21)
        r.font.color.rgb = INK_SOFT
        set_bullet(p, ACCENT)

    footer(slide, page_num, total, on_dark=False)
    if s["notes"]:
        slide.notes_slide.notes_text_frame.text = "\n".join(s["notes"])


def build_terminal(prs, s, page_num, total):
    slide = new_slide(prs)
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = SURFACE
    header_block(slide, s["eyebrow"], s["title"])

    win_x, win_y = Inches(0.9), Inches(2.05)
    win_w, win_h = Inches(11.5), Inches(4.55)
    add_rect(slide, win_x, win_y, win_w, win_h, TERM_BG, rounded=True)

    for i, c in enumerate((RGBColor(0xE0, 0x6C, 0x6C), RGBColor(0xE0, 0xB4, 0x5C), RGBColor(0x6C, 0xC2, 0x8E))):
        dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, win_x + Inches(0.3 + i * 0.28), win_y + Inches(0.28), Inches(0.16), Inches(0.16))
        dot.fill.solid(); dot.fill.fore_color.rgb = c
        dot.line.fill.background(); dot.shadow.inherit = False

    _, tf = add_text(slide, win_x + Inches(0.4), win_y + Inches(0.75), win_w - Inches(0.8), win_h - Inches(1.1))
    for i, line in enumerate(s["bullets"]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(10)
        r = p.add_run()
        if line.startswith("$ "):
            r.text = line
            r.font.color.rgb = ACCENT_ON_DARK
            r.font.bold = True
        elif line.startswith("# "):
            r.text = line
            r.font.color.rgb = TERM_MUTED
        else:
            r.text = line
            r.font.color.rgb = TERM_TEXT
        r.font.name = FONT_MONO
        r.font.size = Pt(16)
        no_bullet(p)

    footer(slide, page_num, total, on_dark=False)
    if s["notes"]:
        slide.notes_slide.notes_text_frame.text = "\n".join(s["notes"])


def build_diagram(prs, s, page_num, total):
    slide = new_slide(prs)
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = SURFACE
    header_block(slide, s["eyebrow"], s["title"])

    def box(x, y, w, h, label, sub=""):
        add_bordered_rect(slide, x, y, w, h, ACCENT_SOFT, ACCENT, rounded=True, line_pt=1.25)
        tf = slide.shapes[-1].text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = tf.margin_right = Emu(91440)
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = label
        r.font.name = FONT_BODY
        r.font.size = Pt(15)
        r.font.bold = True
        r.font.color.rgb = INK
        if sub:
            p2 = tf.add_paragraph()
            p2.alignment = PP_ALIGN.CENTER
            r2 = p2.add_run()
            r2.text = sub
            r2.font.name = FONT_BODY
            r2.font.size = Pt(11)
            r2.font.color.rgb = INK_SOFT
        return (x + w, y + h // 2), (x, y + h // 2)  # (right-mid, left-mid)

    left_out, _ = box(Inches(1.0), Inches(3.55), Inches(2.3), Inches(1.0), "Digest files", "from Module 1")

    agent_ys = [Inches(2.35), Inches(3.55), Inches(4.75)]
    agent_names = ["Agent A", "Agent B", "Agent C"]
    agent_inpts, agent_outs = [], []
    for ay, name in zip(agent_ys, agent_names):
        r_pt, l_pt = box(Inches(5.35), ay, Inches(2.3), Inches(0.9), name, "one slice each")
        agent_outs.append(r_pt)
        agent_inpts.append(l_pt)

    right_in, _ = box(Inches(9.7), Inches(3.55), Inches(2.4), Inches(1.0), "Synthesis", "scored findings")

    for l_pt in agent_inpts:
        add_connector(slide, left_out[0], left_out[1], l_pt[0], l_pt[1], color=ACCENT, weight_pt=1.75)
    for r_pt in agent_outs:
        add_connector(slide, r_pt[0], r_pt[1], right_in[0], right_in[1], color=ACCENT, weight_pt=1.75)

    if s["bullets"]:
        _, tf = add_text(slide, Inches(0.9), Inches(6.15), Inches(11.0), Inches(0.6))
        run_in(tf, s["bullets"][0], font=FONT_BODY, size=15, color=INK_SOFT)

    footer(slide, page_num, total, on_dark=False)
    if s["notes"]:
        slide.notes_slide.notes_text_frame.text = "\n".join(s["notes"])


def build_ladder(prs, s, page_num, total):
    slide = new_slide(prs)
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = SURFACE
    header_block(slide, s["eyebrow"], s["title"])

    n = len(s["bullets"])
    rung_h = Inches(0.85)
    gap = Inches(0.18)
    total_h = n * rung_h + (n - 1) * gap
    y0 = Inches(2.3)
    max_w = Inches(10.6)
    step_in = Inches(0.55)

    for i, b in enumerate(s["bullets"]):
        label, desc = split_label(b)
        fill_color, text_color = RUNG_COLORS[min(i, len(RUNG_COLORS) - 1)]
        y = y0 + (n - 1 - i) * (rung_h + gap)
        w = max_w - (n - 1 - i) * step_in
        x = Inches(0.9)
        add_rect(slide, x, y, w, rung_h, fill_color, rounded=True)
        box = slide.shapes[-1]
        tf = box.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = Inches(0.3)
        p = tf.paragraphs[0]
        r = p.add_run()
        r.text = label
        r.font.name = FONT_BODY
        r.font.size = Pt(18)
        r.font.bold = True
        r.font.color.rgb = text_color
        if desc:
            r2 = p.add_run()
            r2.text = "   " + desc
            r2.font.name = FONT_BODY
            r2.font.size = Pt(15)
            r2.font.bold = False
            r2.font.color.rgb = text_color

    footer(slide, page_num, total, on_dark=False)
    if s["notes"]:
        slide.notes_slide.notes_text_frame.text = "\n".join(s["notes"])


def build_grid(prs, s, page_num, total):
    slide = new_slide(prs)
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = SURFACE
    header_block(slide, s["eyebrow"], s["title"])

    items = s["bullets"]
    cols = 2
    rows = math.ceil(len(items) / cols)
    gap = Inches(0.25)
    area_w, area_h = Inches(11.5), Inches(4.6)
    cell_w = (area_w - gap * (cols - 1)) // cols
    cell_h = (area_h - gap * (rows - 1)) // rows
    x0, y0 = Inches(0.9), Inches(2.15)

    for i, b in enumerate(items):
        label, desc = split_label(b)
        row, col = divmod(i, cols)
        x = x0 + col * (cell_w + gap)
        y = y0 + row * (cell_h + gap)
        add_bordered_rect(slide, x, y, cell_w, cell_h, SURFACE, LINE, rounded=True, line_pt=1.0)
        add_rect(slide, x, y, Emu(45720), cell_h, ACCENT, rounded=False)
        _, tf = add_text(slide, x + Inches(0.25), y + Inches(0.12), cell_w - Inches(0.5), cell_h - Inches(0.24), anchor=MSO_ANCHOR.MIDDLE)
        run_in(tf, label, font=FONT_BODY, size=15, color=INK, bold=True)
        if desc:
            run_in(tf, desc, font=FONT_BODY, size=12, color=INK_SOFT, new_para=True)

    footer(slide, page_num, total, on_dark=False)
    if s["notes"]:
        slide.notes_slide.notes_text_frame.text = "\n".join(s["notes"])


BUILDERS = {
    "title": build_title,
    "section": build_section,
    "statement": build_statement,
    "cards": build_cards,
    "checklist": build_checklist,
    "content": build_content,
    "terminal": build_terminal,
    "diagram": build_diagram,
    "ladder": build_ladder,
    "grid": build_grid,
}


def build(slides):
    prs = Presentation()
    prs.slide_width = SW
    prs.slide_height = SH
    total = len(slides)
    for s in slides:
        fn = BUILDERS.get(s["type"], build_content)
        fn(prs, s, s["num"], total)
    prs.save(OUT)
    print(f"Wrote {len(slides)} slides to {OUT}")


def main():
    if not SRC.exists():
        print(f"Missing {SRC}")
        sys.exit(1)
    slides = parse_slides(SRC.read_text(encoding="utf-8"))
    if not slides:
        print("No slides parsed, check slide-content.md formatting (## Slide N: Title).")
        sys.exit(1)
    build(slides)


if __name__ == "__main__":
    main()
