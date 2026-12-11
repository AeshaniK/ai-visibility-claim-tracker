#!/usr/bin/env python3
"""
One-page recruiter-facing case study PDF for Aeshani Kumar's capstone project.
Layout:
  LEFT:  The Problem -> Why It Matters -> Key Findings -> The Approach -> Data at a Glance
  RIGHT: Recommendations -> Deliverables -> Research Scope
  BOTTOM: Skills bar
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.platypus import Paragraph, Frame
from reportlab.lib.styles import ParagraphStyle

# --- Colors ---
DEEP_PURPLE = HexColor("#2D1B4E")
BODY_TEXT = HexColor("#2D2832")
TEAL = HexColor("#00B4B8")
AMBER = HexColor("#E8A530")
PINK = HexColor("#D4357A")
MUTED = HexColor("#7A7580")
PAGE_BG = HexColor("#FAF8F6")
WHITE = HexColor("#FFFFFF")
AMBER_LIGHT = HexColor("#FEF7E8")
BORDER = HexColor("#E0DCDA")
CORAL = HexColor("#E86A50")

W, H = letter


def draw_rounded_rect(c, x, y, w, h, r=8, fill_color=WHITE, stroke_color=None, stroke_width=0.5):
    c.saveState()
    c.setFillColor(fill_color)
    if stroke_color:
        c.setStrokeColor(stroke_color)
        c.setLineWidth(stroke_width)
    p = c.beginPath()
    p.roundRect(x, y, w, h, r)
    c.drawPath(p, fill=1, stroke=1 if stroke_color else 0)
    c.restoreState()


def draw_bulleted_para(c, x, y, width, text, style, bullet_color, indent=14):
    """y = top of block. Returns height consumed."""
    s = ParagraphStyle('tmp', parent=style, leftIndent=indent, firstLineIndent=0)
    p = Paragraph(text, s)
    pw, ph = p.wrap(width, 300)
    draw_y = y - ph
    p.drawOn(c, x, draw_y)
    first_baseline = draw_y + ph - s.fontSize
    by = first_baseline + (s.fontSize - 5) / 2 - 0.5
    c.saveState()
    c.setFillColor(bullet_color)
    bp = c.beginPath()
    bp.roundRect(x + 2, by, 5, 5, 1.5)
    c.drawPath(bp, fill=1, stroke=0)
    c.restoreState()
    return ph


def draw_horiz_bar(c, x, y, max_w, pct, bar_h, color):
    """Draw a rounded horizontal bar at pct of max_w."""
    bw = max(max_w * pct, 6)
    c.saveState()
    c.setFillColor(color)
    bp = c.beginPath()
    bp.roundRect(x, y, bw, bar_h, 3)
    c.drawPath(bp, fill=1, stroke=0)
    c.restoreState()


def build_pdf():
    c = canvas.Canvas("/mnt/user-data/outputs/Aeshani_Kumar_Case_Study.pdf", pagesize=letter)
    c.setTitle("Case Study: AI Visibility Tracker")
    c.setAuthor("Aeshani Kumar")

    c.setFillColor(PAGE_BG)
    c.rect(0, 0, W, H, fill=1, stroke=0)

    mx = 40
    cw = W - 2 * mx

    # === HEADER ===
    hh = 82
    c.setFillColor(DEEP_PURPLE)
    c.rect(0, H - hh, W, hh, fill=1, stroke=0)
    c.setFillColor(PINK)
    c.rect(0, H - hh, W, 3, fill=1, stroke=0)

    c.setFont("Helvetica-Bold", 16); c.setFillColor(WHITE)
    c.drawString(mx, H - 34, "AI Visibility & Claim-Verifiability Tracker")
    c.setFont("Helvetica", 9.5); c.setFillColor(HexColor("#C8B8D8"))
    c.drawString(mx, H - 49, "Auditing How AI Assistants Represent Consumer Skincare Brands")
    c.setFont("Helvetica", 8); c.setFillColor(HexColor("#A090B0"))
    c.drawString(mx, H - 66, "Aeshani Kumar  |  MS Marketing Analytics, Wright State University  |  December 2026")

    # === LAYOUT ===
    ys = H - hh - 16
    gap = 18
    col = (cw - gap) / 2
    lx = mx
    rx = mx + col + gap

    bar_h = 54
    bar_y = 34

    def section_header(x, y, text):
        c.setFont("Helvetica-Bold", 9); c.setFillColor(TEAL)
        c.drawString(x, y, text)
        uw = c.stringWidth(text, "Helvetica-Bold", 9) + 4
        c.setStrokeColor(TEAL); c.setLineWidth(1.5)
        c.line(x, y - 3, x + uw, y - 3)

    body = ParagraphStyle('body', fontName='Helvetica', fontSize=7.8, leading=11, textColor=BODY_TEXT, alignment=TA_JUSTIFY)
    find = ParagraphStyle('find', fontName='Helvetica', fontSize=7.8, leading=11, textColor=BODY_TEXT)

    SEC_GAP = 16

    # ===================== LEFT COLUMN =====================

    cy = ys

    # --- THE PROBLEM ---
    section_header(lx, cy, "THE PROBLEM")
    ptxt = (
        "Consumers increasingly ask AI assistants for skincare recommendations, "
        "but no framework existed to measure <b>which brands AI surfaces</b>, "
        "<b>in what order</b>, and <b>whether the claims are traceable</b> to credible sources. "
        "Marketers had no way to audit this emerging channel or benchmark their brand's AI presence "
        "against competitors."
    )
    p = Paragraph(ptxt, body); pw, ph = p.wrap(col, 200)
    p.drawOn(c, lx, cy - 9 - ph); cy = cy - 9 - ph

    # --- WHY IT MATTERS ---
    cy -= SEC_GAP
    section_header(lx, cy, "WHY IT MATTERS")
    stxt = (
        "AI-generated recommendations are becoming a <b>primary discovery channel</b> for consumers. "
        "Brands that structure content for AI retrieval today will capture visibility that competitors "
        "cannot reverse-engineer later. This research gives marketing teams a <b>structured audit that goes beyond visibility to measure claim verifiability</b> "
        "and a live dashboard to track their AI presence as a distinct channel metric alongside organic search and paid media. "
        "The methodology is <b>platform-agnostic and scalable</b>, extending to any product category or market."
    )
    sp = Paragraph(stxt, body); _, sph = sp.wrap(col, 200)
    sp.drawOn(c, lx, cy - 9 - sph); cy = cy - 9 - sph

    # --- KEY FINDINGS ---
    cy -= SEC_GAP
    section_header(lx, cy, "RESULTS")
    findings = [
        "<b>Share of voice concentration:</b> CeraVe and La Roche-Posay captured over half of all brand mentions across assistants. Social-media-built brands (Glossier, Bubble) were nearly invisible.",
        "<b>Transparency gap:</b> 68.9% of AI recommendation language traced to brand-owned marketing material. Only 4.7% pointed to independent editorial; 0.9% to peer-reviewed research.",
        "<b>Assistant fingerprints:</b> Each AI showed distinct behavior. Gemini withheld recommendations on 25% of prompts until users specified skin type.",
        "<b>Ranking instability:</b> Brand positions shifted meaningfully week over week, particularly after platform configuration changes.",
    ]
    bcols = [TEAL, AMBER, PINK, CORAL]
    fy = cy - 10
    for i, f in enumerate(findings):
        fh = draw_bulleted_para(c, lx, fy, col, f, find, bcols[i])
        fy -= fh + 8
    cy = fy

    # --- THE APPROACH ---
    cy -= SEC_GAP
    section_header(lx, cy, "THE APPROACH")
    atxt = (
        "Designed a longitudinal content analysis across <b>4 AI assistants</b> "
        "(ChatGPT, Gemini, Copilot, Perplexity), <b>10 skincare brands</b>, and "
        "<b>30 customer-intent prompts</b> over 8 weekly collection rounds. "
        "Built a three-layer scoring rubric locked before data collection: "
        "<b>Layer 1</b> tracked visibility (brand named, rank position, source cited); "
        "<b>Layer 2</b> classified stated reason (evidence-based, attribute-based, prominence-based); "
        "<b>Layer 3</b> assessed claim verifiability (source type, credibility traceability). "
        "Total dataset: <b>3,661 scored data rows</b>, all hand-coded as <b>sole researcher "
        "and analyst</b>, with intracoder reliability verified."
    )
    ap = Paragraph(atxt, body); _, aph = ap.wrap(col, 200)
    ap.drawOn(c, lx, cy - 9 - aph); cy = cy - 9 - aph

    # --- EXPLORE FURTHER (GitHub link) ---
    cy -= 12
    link_style = ParagraphStyle('link', fontName='Helvetica', fontSize=7, leading=9, textColor=MUTED)
    link_p = Paragraph(
        '<b>EXPLORE FURTHER</b>  ·  '
        '<a href="https://github.com/AeshaniK/ai-visibility-claim-tracker.git" color="#00B4B8">'
        'github.com/AeshaniK/ai-visibility-claim-tracker.git</a>',
        link_style
    )
    _, lph = link_p.wrap(col, 30)
    link_p.drawOn(c, lx, cy - lph); cy = cy - lph

    # --- KEY NUMBERS (moved from right panel) ---
    cy -= 14
    stats_left = [
        ("3,661", "Scored Rows", TEAL),
        ("4", "AI Assistants", AMBER),
        ("8", "Weekly Rounds", PINK),
    ]
    stat_box_gap = 6
    stat_box_w = (col - 2 * stat_box_gap) / 3
    stat_box_h = 40
    for i, (num, lab, color) in enumerate(stats_left):
        bx = lx + i * (stat_box_w + stat_box_gap)
        by_stat = cy - stat_box_h
        draw_rounded_rect(c, bx, by_stat, stat_box_w, stat_box_h, r=8,
                          fill_color=WHITE, stroke_color=BORDER)
        c.setFont("Helvetica-Bold", 22); c.setFillColor(color)
        c.drawCentredString(bx + stat_box_w/2, by_stat + 16, num)
        c.setFont("Helvetica", 6); c.setFillColor(MUTED)
        c.drawCentredString(bx + stat_box_w/2, by_stat + 5, lab)

    # ===================== RIGHT COLUMN =====================

    cy_r = ys

    # --- RECOMMENDATIONS ---
    section_header(rx, cy_r, "RECOMMENDATIONS")
    recs = [
        ("1", TEAL, "Treat AI as a Measurable Channel", "Track brand visibility in AI responses as a distinct metric alongside organic search and paid media."),
        ("2", AMBER, "Build Content AI Can Cite", "Structure claim-specific pages with retrievable sourcing so AI attributes, not just parrots."),
        ("3", PINK, "Get Ahead of Source Transparency", "Brands backed by peer-reviewed evidence are positioned first as AI moves toward citation."),
    ]
    rtitle_style = ParagraphStyle('rt', fontName='Helvetica-Bold', fontSize=7.8, leading=11, textColor=BODY_TEXT)
    rdesc = ParagraphStyle('rd', fontName='Helvetica', fontSize=7.8, leading=11, textColor=BODY_TEXT)
    ry = cy_r - 15
    text_w = col - 26
    for num, color, title, desc in recs:
        tp = Paragraph(title, rtitle_style); _, tph = tp.wrap(text_w, 30)
        tp.drawOn(c, rx + 22, ry - tph)
        # Align number baseline with title first-line baseline
        # Paragraph baseline = drawOn_y + descent; title fontSize=8, leading=11
        # Number font is 18pt, so shift up by the difference in cap height
        c.setFont("Helvetica-Bold", 18); c.setFillColor(color)
        c.drawString(rx, ry - 8 - 3, num)
        rp = Paragraph(desc, rdesc); _, rph = rp.wrap(text_w, 60)
        rp.drawOn(c, rx + 22, ry - tph - 2 - rph)
        ry -= tph + rph + 13

    # --- BUSINESS IMPACT ---
    dy = ry - SEC_GAP + 6
    section_header(rx, dy, "BUSINESS IMPACT")
    impact_style = ParagraphStyle('imp', fontName='Helvetica', fontSize=7.8, leading=11, textColor=BODY_TEXT)
    impacts = [
        "<b>Platform-Agnostic:</b> Works across ChatGPT, Gemini, Copilot, Perplexity — scales to any AI assistant.",
        "<b>Category-Scalable:</b> Built for skincare; rubric extends to any product vertical.",
        "<b>Closes the Loop:</b> Brands can measure whether content changes shift AI visibility.",
        "<b>Compliance-Ready:</b> Evidence trail in place ahead of AI transparency regulation.",
    ]
    icols = [TEAL, AMBER, PINK, CORAL]
    iy = dy - 12
    for i, itxt in enumerate(impacts):
        ih = draw_bulleted_para(c, rx, iy, col, itxt, impact_style, icols[i])
        iy -= ih + 6
    dy = iy

    # --- RESEARCH SCOPE ---
    sy = dy - SEC_GAP
    section_header(rx, sy, "RESEARCH SCOPE")
    scs = ParagraphStyle('sc', fontName='Helvetica', fontSize=7.8, leading=11, textColor=BODY_TEXT)
    scope = [
        ("<b>Brands:</b> CeraVe, La Roche-Posay, The Ordinary, SkinCeuticals, Paula's Choice, Drunk Elephant, Biossance, Youth To The People, Glossier, Bubble", TEAL),
        ("<b>Prompts:</b> 30 customer-intent queries across 8 categories: open-recommendation, concern, ingredient, budget, comparison, claim-check, sustainability, social", AMBER),
        ("<b>Collection:</b> Oct 7 to Nov 25, 2026 (8 weekly rounds), all responses captured with screenshots and timestamps", PINK),
    ]
    sy -= 12
    for item, bc in scope:
        sh = draw_bulleted_para(c, rx, sy, col, item, scs, bc)
        sy -= sh + 6

    # --- DATA AT A GLANCE (visual metrics panel) ---
    sy -= SEC_GAP
    section_header(rx, sy, "DATA AT A GLANCE")

    panel_top = sy - 10
    panel_h = panel_top - (bar_y + bar_h + 12)
    draw_rounded_rect(c, rx, bar_y + bar_h + 12, col, panel_h, r=10,
                      fill_color=WHITE, stroke_color=BORDER)

    inner_x = rx + 12
    inner_w = col - 24

    # -- Share of Voice bars --
    sov_y = panel_top - 14
    c.setFont("Helvetica-Bold", 8.5); c.setFillColor(DEEP_PURPLE)
    c.drawString(inner_x, sov_y, "SHARE OF VOICE BY BRAND")

    sov_brands = [
        ("CeraVe", 0.26, TEAL),
        ("La Roche-Posay", 0.25, TEAL),
        ("The Ordinary", 0.17, AMBER),
        ("SkinCeuticals", 0.13, AMBER),
        ("Paula's Choice", 0.12, PINK),
    ]
    bar_max_w = inner_w * 0.50
    label_x = inner_x
    bar_x = inner_x + inner_w * 0.36
    pct_x = bar_x + bar_max_w + 4
    bh = 8
    by = sov_y - 14
    for name, pct, color in sov_brands:
        c.setFont("Helvetica", 7.5); c.setFillColor(BODY_TEXT)
        c.drawString(label_x, by + 1, name)
        draw_horiz_bar(c, bar_x, by - 1, bar_max_w, pct, bh, color)
        c.setFont("Helvetica-Bold", 7); c.setFillColor(MUTED)
        c.drawString(pct_x, by + 1, f"{int(pct*100)}%")
        by -= 13

    # Divider line
    div_y = by - 4
    c.setStrokeColor(BORDER); c.setLineWidth(0.5)
    c.line(inner_x, div_y, inner_x + inner_w, div_y)

    # -- Source Credibility Breakdown --
    src_y = div_y - 14
    c.setFont("Helvetica-Bold", 7.5); c.setFillColor(DEEP_PURPLE)
    c.drawString(inner_x, src_y, "SOURCE CREDIBILITY BREAKDOWN")

    # Stacked horizontal bar
    src_bar_y = src_y - 14
    segments = [
        (0.689, AMBER),
        (0.047, TEAL),
        (0.009, PINK),
        (0.255, HexColor("#D0CCC8")),
    ]
    sx = inner_x
    total_w = inner_w
    for pct, color in segments:
        sw = total_w * pct
        if sw > 2:
            c.saveState()
            c.setFillColor(color)
            bp = c.beginPath()
            bp.roundRect(sx, src_bar_y, max(sw, 4), 10, 2)
            c.drawPath(bp, fill=1, stroke=0)
            c.restoreState()
        sx += sw

    # Legend for stacked bar (single row, compact labels)
    leg_y = src_bar_y - 12
    leg_items = [
        ("Brand-Owned 69%", AMBER),
        ("Editorial 5%", TEAL),
        ("Peer-Rev 1%", PINK),
        ("Other 25%", HexColor("#D0CCC8")),
    ]
    lx_pos = inner_x
    for label, color in leg_items:
        c.setFillColor(color)
        bp2 = c.beginPath(); bp2.roundRect(lx_pos, leg_y + 1, 4, 4, 1.5)
        c.drawPath(bp2, fill=1, stroke=0)
        c.setFont("Helvetica", 5); c.setFillColor(MUTED)
        c.drawString(lx_pos + 6, leg_y + 1, label)
        lx_pos += c.stringWidth(label, "Helvetica", 5) + 10

    # (Stats moved to left column for better spacing)

    # ===================== SKILLS BAR =====================
    draw_rounded_rect(c, mx, bar_y, cw, bar_h, r=10,
                      fill_color=AMBER_LIGHT, stroke_color=HexColor("#E8D5A0"))
    c.setFont("Helvetica-Bold", 7.5); c.setFillColor(DEEP_PURPLE)
    c.drawString(mx + 12, bar_y + bar_h - 14, "SKILLS DEMONSTRATED")

    skills = [
        "Market Research", "Content Analysis", "Research Design",
        "Data Collection", "Data Analysis", "Microsoft Excel (Advanced)",
        "Looker Studio", "Data Visualization",
        "Competitive Intelligence", "AI Engine Optimization (AEO)",
    ]
    px = mx + 12; py = bar_y + bar_h - 30
    for sk in skills:
        tw = c.stringWidth(sk, "Helvetica", 6.5) + 12
        if px + tw > mx + cw - 12: px = mx + 12; py -= 15
        draw_rounded_rect(c, px, py, tw, 13, r=6, fill_color=WHITE, stroke_color=AMBER)
        c.setFont("Helvetica", 6.5); c.setFillColor(HexColor("#B8860B"))
        c.drawCentredString(px + tw/2, py + 3.5, sk)
        px += tw + 4

    # === FOOTER ===
    c.setFont("Helvetica", 6.5); c.setFillColor(MUTED)
    c.drawString(mx, 14, "MKT 7970-02 MS Marketing Capstone  |  Wright State University  |  Fall 2026")
    c.drawRightString(W - mx, 14, "aeshani.kumar@wright.edu")

    c.save()
    print("PDF created successfully.")

if __name__ == "__main__":
    build_pdf()
