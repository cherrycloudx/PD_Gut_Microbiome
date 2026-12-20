#!/usr/bin/env python3
"""
Generate a clean, humanized, easy-to-explain 12-slide defense presentation (.pptx)
for Afreen Jahan's M.Sc. Bioinformatics Minor Project.
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FIG_DIR = os.path.join(BASE_DIR, "docs", "report", "figures")
LOGO_PATH = os.path.join(BASE_DIR, "docs", "report", "jmi_logo.jpeg")
OUT_PPTX = os.path.join(BASE_DIR, "docs", "presentation", "PD_Gut_Microbiome_Final_Defense.pptx")

FONT_FAMILY = "Calibri"
BG_LIGHT = RGBColor(248, 250, 252)
NAVY = RGBColor(20, 45, 85)
TEAL = RGBColor(15, 118, 110)
CORAL = RGBColor(185, 28, 28)
TEXT_DARK = RGBColor(30, 41, 59)
TEXT_MUTED = RGBColor(100, 116, 139)
WHITE = RGBColor(255, 255, 255)
CARD_BG = RGBColor(255, 255, 255)
CARD_BORDER = RGBColor(203, 213, 225)
SOFT_BLUE = RGBColor(239, 246, 255)
SOFT_TEAL = RGBColor(240, 253, 250)
SOFT_RED = RGBColor(254, 242, 242)


def set_bg(slide, color=BG_LIGHT):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_header(slide, title_text, subtitle_text, slide_num):
    # Top accent bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.10))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    # Title
    tb = slide.shapes.add_textbox(Inches(0.65), Inches(0.28), Inches(11.6), Inches(0.65))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = title_text
    r.font.name = FONT_FAMILY
    r.font.size = Pt(28)
    r.font.bold = True
    r.font.color.rgb = NAVY

    # Subtitle
    if subtitle_text:
        sb = slide.shapes.add_textbox(Inches(0.65), Inches(0.88), Inches(11.8), Inches(0.38))
        stf = sb.text_frame
        stf.word_wrap = True
        stf.margin_left = stf.margin_right = stf.margin_top = stf.margin_bottom = 0
        sp = stf.paragraphs[0]
        sr = sp.add_run()
        sr.text = subtitle_text
        sr.font.name = FONT_FAMILY
        sr.font.size = Pt(15)
        sr.font.color.rgb = TEAL
        sr.font.bold = True

    # Footer
    ft = slide.shapes.add_textbox(Inches(0.65), Inches(7.12), Inches(10.5), Inches(0.28))
    ftf = ft.text_frame
    ftf.margin_left = ftf.margin_top = 0
    fp = ftf.paragraphs[0]
    fr = fp.add_run()
    fr.text = "Afreen Jahan (25MBI006)  |  M.Sc. Bioinformatics, Jamia Millia Islamia"
    fr.font.name = FONT_FAMILY
    fr.font.size = Pt(11)
    fr.font.color.rgb = TEXT_MUTED

    pn = slide.shapes.add_textbox(Inches(11.8), Inches(7.12), Inches(0.9), Inches(0.28))
    ptf = pn.text_frame
    ptf.margin_right = ptf.margin_top = 0
    pp = ptf.paragraphs[0]
    pp.alignment = PP_ALIGN.RIGHT
    pr = pp.add_run()
    pr.text = f"{slide_num} / 12"
    pr.font.name = FONT_FAMILY
    pr.font.size = Pt(11)
    pr.font.bold = True
    pr.font.color.rgb = TEXT_MUTED


def add_card(slide, left, top, width, height, title, bullets, fill_color=CARD_BG, accent=NAVY, body_pt=16):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.adjustments[0] = 0.03
    card.fill.solid()
    card.fill.fore_color.rgb = fill_color
    card.line.color.rgb = CARD_BORDER
    card.line.width = Pt(1)

    # Left accent stripe
    stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top + 0.12), Inches(0.08), Inches(height - 0.24))
    stripe.fill.solid()
    stripe.fill.fore_color.rgb = accent
    stripe.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(left + 0.24), Inches(top + 0.16), Inches(width - 0.38), Inches(height - 0.28))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

    if title:
        p0 = tf.paragraphs[0]
        p0.space_after = Pt(8)
        r0 = p0.add_run()
        r0.text = title
        r0.font.name = FONT_FAMILY
        r0.font.size = Pt(body_pt + 2)
        r0.font.bold = True
        r0.font.color.rgb = accent
        first = False
    else:
        first = True

    for b in bullets:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(7)
        p.line_spacing = 1.2
        if isinstance(b, tuple):
            lead, rest = b
            r1 = p.add_run()
            r1.text = "• " + lead + " "
            r1.font.name = FONT_FAMILY
            r1.font.size = Pt(body_pt)
            r1.font.bold = True
            r1.font.color.rgb = TEXT_DARK
            r2 = p.add_run()
            r2.text = rest
            r2.font.name = FONT_FAMILY
            r2.font.size = Pt(body_pt)
            r2.font.color.rgb = TEXT_DARK
        else:
            r = p.add_run()
            r.text = "• " + b
            r.font.name = FONT_FAMILY
            r.font.size = Pt(body_pt)
            r.font.color.rgb = TEXT_DARK


def add_stat_box(slide, left, top, width, height, big_num, label, color=NAVY, bg=WHITE):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.adjustments[0] = 0.06
    box.fill.solid()
    box.fill.fore_color.rgb = bg
    box.line.color.rgb = color
    box.line.width = Pt(1.5)

    tb = slide.shapes.add_textbox(Inches(left + 0.12), Inches(top + 0.12), Inches(width - 0.24), Inches(height - 0.22))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE

    p1 = tf.paragraphs[0]
    p1.alignment = PP_ALIGN.CENTER
    p1.space_after = Pt(4)
    r1 = p1.add_run()
    r1.text = big_num
    r1.font.name = FONT_FAMILY
    r1.font.size = Pt(24)
    r1.font.bold = True
    r1.font.color.rgb = color

    p2 = tf.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    r2 = p2.add_run()
    r2.text = label
    r2.font.name = FONT_FAMILY
    r2.font.size = Pt(13)
    r2.font.color.rgb = TEXT_DARK


def add_image_card(slide, img_path, left, top, width, height, caption):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.adjustments[0] = 0.02
    card.fill.solid()
    card.fill.fore_color.rgb = WHITE
    card.line.color.rgb = CARD_BORDER
    card.line.width = Pt(1)

    slide.shapes.add_picture(img_path, Inches(left + 0.12), Inches(top + 0.10), width=Inches(width - 0.24))

    if caption:
        cap = slide.shapes.add_textbox(Inches(left + 0.12), Inches(top + height - 0.36), Inches(width - 0.24), Inches(0.3))
        ctf = cap.text_frame
        ctf.word_wrap = True
        cp = ctf.paragraphs[0]
        cp.alignment = PP_ALIGN.CENTER
        cr = cp.add_run()
        cr.text = caption
        cr.font.name = FONT_FAMILY
        cr.font.size = Pt(11.5)
        cr.font.italic = True
        cr.font.color.rgb = TEXT_MUTED


def set_notes(slide, text):
    notes_slide = slide.notes_slide
    notes_slide.notes_text_frame.text = text


def build_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # SLIDE 1: TITLE
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, NAVY)
    accent = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.28), Inches(7.5))
    accent.fill.solid()
    accent.fill.fore_color.rgb = TEAL
    accent.line.fill.background()

    if os.path.exists(LOGO_PATH):
        logo_bg = s1.shapes.add_shape(MSO_SHAPE.OVAL, Inches(11.2), Inches(0.55), Inches(1.5), Inches(1.5))
        logo_bg.fill.solid()
        logo_bg.fill.fore_color.rgb = WHITE
        logo_bg.line.fill.background()
        s1.shapes.add_picture(LOGO_PATH, Inches(11.42), Inches(0.72), width=Inches(1.06))

    tb = s1.shapes.add_textbox(Inches(0.85), Inches(1.15), Inches(10.1), Inches(2.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.space_after = Pt(14)
    r = p.add_run()
    r.text = "MINOR PROJECT PRESENTATION  |  M.SC. BIOINFORMATICS (SEMESTER III)"
    r.font.name = FONT_FAMILY
    r.font.size = Pt(14)
    r.font.bold = True
    r.font.color.rgb = RGBColor(153, 246, 228)

    p2 = tf.add_paragraph()
    p2.line_spacing = 1.15
    r2 = p2.add_run()
    r2.text = "Parkinson's Disease Gut Microbiome:\nAn Integrated Computational Analysis of Microbial Taxonomy, Machine Learning and Genome-Scale Metabolic Modelling"
    r2.font.name = FONT_FAMILY
    r2.font.size = Pt(28)
    r2.font.bold = True
    r2.font.color.rgb = WHITE

    info = s1.shapes.add_textbox(Inches(0.85), Inches(4.55), Inches(11.5), Inches(2.2))
    itf = info.text_frame
    itf.word_wrap = True
    lines = [
        ("Presented by: ", "Afreen Jahan  (Roll No.: 25MBI006  |  Enrollment No.: 25-04267)"),
        ("Supervised by: ", "Dr. Rafat Parveen, Hony. Director (IQAC) & Professor, Dept. of Computer Science"),
        ("Institution: ", "Department of Computer Science, Faculty of Sciences, Jamia Millia Islamia  |  December 2026"),
    ]
    for idx, (k, v) in enumerate(lines):
        pi = itf.paragraphs[0] if idx == 0 else itf.add_paragraph()
        pi.space_after = Pt(8)
        rk = pi.add_run()
        rk.text = k
        rk.font.name = FONT_FAMILY
        rk.font.size = Pt(16)
        rk.font.bold = True
        rk.font.color.rgb = RGBColor(153, 246, 228)
        rv = pi.add_run()
        rv.text = v
        rv.font.name = FONT_FAMILY
        rv.font.size = Pt(16)
        rv.font.color.rgb = WHITE
    set_notes(s1, "Good morning respected professors. I am Afreen Jahan, M.Sc. Bioinformatics Semester III. Today I am presenting my minor project on the Parkinson's disease gut microbiome, supervised by Dr. Rafat Parveen.")

    # SLIDE 2: WHY STUDY THE GUT IN PARKINSON'S DISEASE?
    s2 = prs.slides.add_slide(blank)
    set_bg(s2)
    add_header(s2, "Why Study the Gut in a Brain Disease?", "Clinical Motivation & The Gut–Brain Axis", 2)
    add_card(s2, 0.65, 1.45, 5.85, 5.2, "What Happens in Parkinson's Disease (PD)?", [
        ("Brain pathology:", "Loss of dopamine-producing neurons in the substantia nigra causes tremor, rigidity, and slowness of movement."),
        ("Early gut warning signs:", "Chronic constipation often appears years to decades before motor symptoms begin."),
        ("Gut–brain communication:", "The vagus nerve, immune signals, and microbial metabolites constantly link the gut and brain."),
    ], fill_color=WHITE, accent=NAVY, body_pt=17)
    add_card(s2, 6.8, 1.45, 5.85, 5.2, "Why Do Gut Microbes Matter?", [
        ("Protective metabolites:", "Healthy gut bacteria ferment fiber into short-chain fatty acids (SCFAs) like butyrate to nourish the gut lining."),
        ("Confounder challenge:", "Age, sex, and constipation strongly shape gut bacteria—so raw comparisons can mislead."),
        ("Important boundary:", "We test statistical associations, not whether bacteria directly cause PD."),
    ], fill_color=SOFT_TEAL, accent=TEAL, body_pt=17)
    set_notes(s2, "Parkinson's is a brain disorder, yet digestive issues like constipation often appear 10 to 20 years before tremors. Because the gut and brain communicate via the vagus nerve and microbial metabolites like butyrate, we study how gut bacteria differ in PD—while carefully noting that associations do not prove causation.")

    # SLIDE 3: RESEARCH GAP & QUESTION
    s3 = prs.slides.add_slide(blank)
    set_bg(s3)
    add_header(s3, "The Research Gap & Our Central Question", "Moving Beyond Simple 'Bacteria Up / Bacteria Down' Lists", 3)
    add_card(s3, 0.65, 1.45, 12.0, 1.55, "Central Research Question", [
        "Do gut microbial taxonomic shifts, functional pathway potentials, and constraint-based Genome-Scale Metabolic Models (GEMs) provide converging or diverging evidence of metabolic alterations in Parkinson's disease?"
    ], fill_color=SOFT_BLUE, accent=NAVY, body_pt=17)
    add_card(s3, 0.65, 3.25, 3.8, 3.4, "1. Taxonomic Layer", [
        ("Question:", "Who is there?"),
        ("Method:", "16S ASVs + ML & Shotgun species"),
        ("Limit:", "Doesn't show chemical function alone."),
    ], fill_color=WHITE, accent=NAVY, body_pt=16)
    add_card(s3, 4.75, 3.25, 3.8, 3.4, "2. Functional Layer", [
        ("Question:", "What genes are present?"),
        ("Method:", "HUMAnN3 pathways & KOs"),
        ("Limit:", "Gene potential ≠ actual metabolic flux."),
    ], fill_color=WHITE, accent=TEAL, body_pt=16)
    add_card(s3, 8.85, 3.25, 3.8, 3.4, "3. Metabolic Model Layer", [
        ("Question:", "What flux is predicted?"),
        ("Method:", "Hensen & Thiele (2025) GEMs"),
        ("Value:", "Connects species to SCFA capacity."),
    ], fill_color=WHITE, accent=CORAL, body_pt=16)
    set_notes(s3, "Most studies only report which bacteria increased or decreased. Our project asks whether three distinct layers—who is there (taxonomy), what genes they carry (HUMAnN3), and what metabolic flux they can support (GEMs)—agree or disagree.")

    # SLIDE 4: STUDY DESIGN & DATASETS
    s4 = prs.slides.add_slide(blank)
    set_bg(s4)
    add_header(s4, "Study Design: Two Independent Cohorts Kept Separate", "Matching the Right Sequencing Resolution to Each Question", 4)
    add_image_card(s4, os.path.join(FIG_DIR, "integrated_workflow_diagram.png"), 0.65, 1.4, 7.6, 5.4,
                   "Figure: Three-layer computational workflow (cohorts never pooled).")
    add_card(s4, 8.45, 1.4, 4.2, 1.65, "Cohort 1: Aho et al. (2019)", [
        "16S V3–V4 (Finland), PRJEB27564",
        "131 baseline samples (67 PD, 64 Ctrl)",
    ], fill_color=SOFT_BLUE, accent=NAVY, body_pt=15)
    add_card(s4, 8.45, 3.25, 4.2, 1.75, "Cohort 2: Wallen et al. (2022)", [
        "Shotgun (USA), PRJNA834801",
        "724 subjects (490 PD, 234 Ctrl)",
        "719 species, 511 pathways, 8,528 KOs",
    ], fill_color=SOFT_TEAL, accent=TEAL, body_pt=15)
    add_card(s4, 8.45, 5.2, 4.2, 1.6, "GEM Layer: Hensen & Thiele (2025)", [
        "Derived from Wallen cohort",
        "654 reconciled (435 PD, 219 Ctrl)",
    ], fill_color=SOFT_RED, accent=CORAL, body_pt=15)
    set_notes(s4, "We keep the Finnish 16S cohort (131 samples) and the US shotgun cohort (724 samples) strictly separate to avoid batch mixing. We also reconciled Hensen and Thiele's published metabolic model outputs across 654 subjects.")

    # SLIDE 5: 16S DIVERSITY RESULTS
    s5 = prs.slides.add_slide(blank)
    set_bg(s5)
    add_header(s5, "16S Diversity Results (PRJEB27564, n = 131)", "Within-Patient Richness Is Preserved; Overall Composition Shifts Subtly", 5)
    add_image_card(s5, os.path.join(FIG_DIR, "Bray_Curtis_PCoA.png"), 0.65, 1.4, 6.2, 5.35,
                   "Bray–Curtis PCoA (131 samples): significant but overlapping shift.")
    add_card(s5, 7.1, 1.4, 5.55, 2.5, "Alpha Diversity (20k reads, n = 126)", [
        ("Observed ASVs:", "q = 0.5419 (Not significant)"),
        ("Shannon & Simpson:", "q = 0.1910 & 0.0974 (NS)"),
        ("Takeaway:", "PD patients do NOT lose overall gut bacterial richness."),
    ], fill_color=WHITE, accent=TEAL, body_pt=16)
    add_card(s5, 7.1, 4.1, 5.55, 2.65, "Beta Diversity & Date Sensitivity", [
        ("PERMANOVA:", "R² = 0.0241, p = 0.0002 (PERMDISP p = 0.5275)"),
        ("Date sensitivity (n = 128):", "Still significant after month (p = 0.0016) & quarter adjustment (p = 0.0005)."),
        ("Takeaway:", "Real but subtle community shift (~2.4% variance)."),
    ], fill_color=SOFT_BLUE, accent=NAVY, body_pt=16)
    set_notes(s5, "In the 16S cohort (7,501 ASVs, 315 genera), alpha diversity was preserved at 20,000 reads. Beta diversity showed a statistically significant but subtle community shift (R² = 2.4%, p = 0.0002) that remained robust after controlling for sample collection dates.")

    # SLIDE 6: 16S MACHINE LEARNING & CONSENSUS
    s6 = prs.slides.add_slide(blank)
    set_bg(s6)
    add_header(s6, "16S Machine Learning & Consensus Genera", "Modest Predictive Signal Points to Butyrate-Producing Bacteria", 6)
    add_image_card(s6, os.path.join(FIG_DIR, "RF_top20_importance_stability.png"), 0.65, 1.4, 6.2, 5.35,
                   "Random Forest top-20 genus selection stability across 100 CV splits.")
    add_stat_box(s6, 7.1, 1.4, 2.65, 1.35, "0.678 ± 0.022", "Best AUROC (RF 10% CLR)", NAVY, WHITE)
    add_stat_box(s6, 9.95, 1.4, 2.7, 1.35, "32 Models", "10×10-Fold Stratified CV", TEAL, WHITE)
    add_card(s6, 7.1, 2.95, 5.55, 3.8, "Cross-Algorithm Consensus (RF + EN + ANCOM)", [
        ("Honest ML conclusion:", "AUROC ~0.68 shows a real signal, but not strong enough for standalone diagnosis."),
        ("Depleted in PD:", "Blautia (79% RF, EN rank 2) & Agathobacter (77% RF, EN rank 7) — known butyrate producers."),
        ("Enriched in PD:", "Ruthenibacterium (81% RF top-10, ANCOM q = 0.027)."),
        ("ANCOM-BC2 caveat:", "49 nominal genera (q < 0.05), but 0 passed conservative sensitivity."),
    ], fill_color=WHITE, accent=NAVY, body_pt=15.5)
    set_notes(s6, "We tested 32 ML models following Romano et al. (2025). The top AUROC was 0.678, which proves a modest biological signal—not a diagnostic test. Combining Random Forest, Elastic Net, and ANCOM-BC2 highlighted consistent depletion of Blautia and Agathobacter in PD.")

    # SLIDE 7: SHOTGUN METADATA AUDIT
    s7 = prs.slides.add_slide(blank)
    set_bg(s7)
    add_header(s7, "Shotgun Cohort Audit (PRJNA834801, n = 724)", "Why Adjusting for Age, Sex, and Constipation Is Essential", 7)
    add_stat_box(s7, 0.65, 1.45, 2.8, 1.45, "724 Subjects", "490 PD  |  234 Controls", NAVY, WHITE)
    add_stat_box(s7, 3.7, 1.45, 2.8, 1.45, "SMD = +0.735", "Constipation (44.4% vs 11.6%)", CORAL, SOFT_RED)
    add_stat_box(s7, 6.75, 1.45, 2.8, 1.45, "SMD = -0.703", "Female Sex (36.7% vs 70.1%)", CORAL, SOFT_RED)
    add_stat_box(s7, 9.8, 1.45, 2.85, 1.45, "SMD = +0.329", "Age (68.7 vs 65.8 yrs)", TEAL, SOFT_TEAL)
    add_card(s7, 0.65, 3.2, 5.85, 3.55, "Metadata Recovery & Audit Findings", [
        ("BioSample XML parsing:", "Recovered full clinical fields missing from public ENA run tables."),
        ("Strict QC:", "0 case-status disagreements; documented exclusion of 1 archive-only sample (DP344)."),
        ("Why it matters:", "Without adjustment, sex and age imbalances can create false microbiome hits."),
    ], fill_color=WHITE, accent=NAVY, body_pt=16)
    add_card(s7, 6.8, 3.2, 5.85, 3.55, "Our Two-Model MaAsLin2 Strategy", [
        ("Model M1 (Baseline):", "PD_status + Sequencing depth + Collection method."),
        ("Model M2 (Adjusted):", "Adds Age + Sex as fixed covariates."),
        ("Robustness rule:", "Only features significant (BH q < 0.05) in BOTH M1 and M2 are called robust."),
    ], fill_color=SOFT_BLUE, accent=TEAL, body_pt=16)
    set_notes(s7, "When we audited the 724-sample Wallen shotgun cohort, we found massive baseline imbalances: PD patients had much higher constipation (44% vs 12%), fewer females (37% vs 70%), and older age. Therefore, we ran both an unadjusted model (M1) and an age-and-sex adjusted model (M2).")

    # SLIDE 8: SHOTGUN SPECIES & PATHWAY RESULTS
    s8 = prs.slides.add_slide(blank)
    set_bg(s8)
    add_header(s8, "Shotgun Species & Pathway Results (M1 vs. M2)", "38 Bacterial Species & 168 Pathways Remain Robust After Adjustment", 8)
    add_image_card(s8, os.path.join(FIG_DIR, "wallen_robust_38_species_M2.png"), 0.65, 1.35, 6.1, 5.5,
                   "38 robust PD-associated species (q < 0.05 in both M1 and M2).")
    add_card(s8, 7.0, 1.35, 5.65, 2.55, "Robustly Depleted in PD (12 Species)", [
        ("SCFA / Butyrate producers:", "Roseburia intestinalis (β = -2.57), Fusicatenibacter saccharivorans (-2.08), Anaerostipes hadrus (-1.95), Blautia wexlerae (-1.91), Eubacterium rectale (-1.86), Faecalibacterium prausnitzii (-1.72)."),
    ], fill_color=SOFT_BLUE, accent=NAVY, body_pt=15.5)
    add_card(s8, 7.0, 4.1, 5.65, 2.75, "Robustly Enriched (26 Species) & Functional Impact", [
        ("Enriched in PD:", "Bifidobacterium dentium (+2.12), Actinomyces oris (+1.85), Streptococcus mutans (+1.53), Ruthenibacterium lactatiformans (+1.28)."),
        ("Confounder effect:", "Age/sex adjustment trimmed pathways from 236 (M1) to 181 (M2; 168 shared) & KOs from 1,673 to 1,079."),
    ], fill_color=WHITE, accent=TEAL, body_pt=15.5)
    set_notes(s8, "After adjusting for age and sex, 38 species remained robustly associated with PD: major butyrate producers like Roseburia intestinalis, Blautia wexlerae, and Faecalibacterium prausnitzii were depleted, while Bifidobacterium dentium and Ruthenibacterium lactatiformans were enriched.")

    # SLIDE 9: GEM FLUX CONTRIBUTIONS
    s9 = prs.slides.add_slide(blank)
    set_bg(s9)
    add_header(s9, "Genome-Scale Metabolic Modelling (Hensen & Thiele, 2025)", "Predicted Butyrate Contributions Drop Sharply in PD", 9)
    add_stat_box(s9, 0.65, 1.45, 3.7, 1.4, "653 / 654 Valid", "92.7% mean shadow-price QC", NAVY, WHITE)
    add_stat_box(s9, 4.8, 1.45, 3.7, 1.4, "β = -1.123", "B. wexlerae Butyrate (q=2.68e-8)", CORAL, SOFT_RED)
    add_stat_box(s9, 8.95, 1.45, 3.7, 1.4, "β = -1.078", "F. prausnitzii Butyrate (q=8.03e-7)", CORAL, SOFT_RED)
    add_card(s9, 0.65, 3.15, 5.85, 3.6, "How We Audited & Modelled the GEMs", [
        ("Sample reconciliation:", "Verified 654 subjects (435 PD, 219 Ctrl); flagged 1 sample (DP249) with 0% valid shadow prices."),
        ("Contribution metric:", "Computed −1 × shadow_price × relative_abundance across 5.03M species–reaction records."),
        ("Robust regression:", "Age & sex adjusted OLS with HC3 standard errors + BH correction."),
    ], fill_color=WHITE, accent=NAVY, body_pt=16)
    add_card(s9, 6.8, 3.15, 5.85, 3.6, "Species-Specific SCFA Findings", [
        ("Butyrate loss:", "Both Blautia wexlerae (n = 583) and Faecalibacterium prausnitzii (n = 597) show strong PD reductions."),
        ("Propionate null:", "Bifidobacterium adolescentis propionate contribution (n = 241) is NOT significant (β = +0.423, q = 0.345)."),
        ("Covariate note:", "Male sex independently influenced F. prausnitzii and B. adolescentis models."),
    ], fill_color=SOFT_TEAL, accent=TEAL, body_pt=16)
    set_notes(s9, "Using Hensen and Thiele's whole-body GEM outputs, we audited shadow-price quality across 654 subjects and modeled species-specific SCFA contributions with HC3 robust errors. Both Blautia wexlerae and Faecalibacterium prausnitzii showed highly significant reductions in predicted butyrate contribution in PD.")

    # SLIDE 10: CROSS-LAYER INTEGRATION
    s10 = prs.slides.add_slide(blank)
    set_bg(s10)
    add_header(s10, "Cross-Layer Integration: Agreements & Contrasts", "Comparing Taxa, HUMAnN3 Pathways, and GEM Predictions", 10)
    add_image_card(s10, os.path.join(FIG_DIR, "integrated_HUMAnN_GEM_forest_plot.png"), 0.65, 1.35, 6.3, 5.5,
                   "Forest plot: GEM butyrate contributions vs. HUMAnN3 PWY-5088.")
    add_card(s10, 7.2, 1.35, 5.45, 2.55, "Where Layers Agree (Convergent)", [
        ("Butyrate-producer loss:", "16S (Blautia, Agathobacter) + Shotgun (B. wexlerae, F. prausnitzii, R. intestinalis) + GEM butyrate flux."),
        ("PD-enriched axis:", "16S Ruthenibacterium + Shotgun R. lactatiformans."),
    ], fill_color=SOFT_TEAL, accent=TEAL, body_pt=15.5)
    add_card(s10, 7.2, 4.1, 5.45, 2.75, "Where Layers Diverge (Key Insight)", [
        ("HUMAnN3 vs. GEM:", "Community-wide HUMAnN3 butyrate pathways were null in M2, while glutamate-to-propanoate (PWY-5088) increased in PD (q = 0.0298)."),
        ("Why:", "HUMAnN3 sums gene counts across all species; GEMs capture species-specific network constraints."),
    ], fill_color=SOFT_RED, accent=CORAL, body_pt=15.5)
    set_notes(s10, "This slide shows our core integrative finding. Taxonomically and in GEMs, butyrate producers consistently drop in PD. However, community-wide HUMAnN3 pathways show no change in canonical butyrate pathways and an increase in glutamate-to-propanoate (PWY-5088)—proving that pathway potential and constrained metabolic flux measure different things.")

    # SLIDE 11: LIMITATIONS & SCIENTIFIC INTEGRITY
    s11 = prs.slides.add_slide(blank)
    set_bg(s11)
    add_header(s11, "Honest Limitations & Scientific Guardrails", "Transparent Reporting of What Our Study Can and Cannot Claim", 11)
    add_card(s11, 0.65, 1.45, 5.85, 2.5, "1. No Paired Metabolomics", [
        "Neither cohort includes matched stool or blood metabolomics.",
        "GEM fluxes are computational predictions, not measured metabolite concentrations.",
    ], fill_color=WHITE, accent=CORAL, body_pt=16)
    add_card(s11, 6.8, 1.45, 5.85, 2.5, "2. No External ML Validation Yet", [
        "16S AUROC (0.678) comes from internal cross-validation on 131 samples.",
        "Not a validated clinical diagnostic biomarker.",
    ], fill_color=WHITE, accent=NAVY, body_pt=16)
    add_card(s11, 0.65, 4.2, 5.85, 2.5, "3. Clinical Confounding & Sensitivity", [
        "Constipation (SMD = 0.735) was audited but not yet forced into M2/GEM models.",
        "16S ANCOM-BC2 hits did not survive conservative sensitivity checks.",
    ], fill_color=WHITE, accent=TEAL, body_pt=16)
    add_card(s11, 6.8, 4.2, 5.85, 2.5, "4. Cohort Separation & Scope", [
        "Aho (16S) and Wallen (Shotgun) were never pooled.",
        "Observational design cannot establish causality.",
    ], fill_color=WHITE, accent=NAVY, body_pt=16)
    set_notes(s11, "Being transparent about limitations is critical. We have no matched metabolomics, no external 16S ML validation yet, constipation still needs dedicated sensitivity modeling, and observational microbiome studies cannot prove causality.")

    # SLIDE 12: CONCLUSION & FUTURE WORK
    s12 = prs.slides.add_slide(blank)
    set_bg(s12)
    add_header(s12, "Conclusion & Future Work", "Key Takeaways and Next Steps", 12)
    add_card(s12, 0.65, 1.45, 5.85, 4.2, "What This Minor Project Achieved", [
        ("16S Pipeline (n = 131):", "End-to-end DADA2, diversity, ANCOM-BC2, and 32-model ML benchmark."),
        ("Shotgun Pipeline (n = 724):", "BioSample XML metadata recovery, covariate audit, and age/sex-adjusted MaAsLin2 (38 robust species, 168 pathways)."),
        ("GEM Integration (n = 654):", "Shadow-price QC and HC3 regression linking B. wexlerae & F. prausnitzii depletion to reduced predicted butyrate capacity."),
    ], fill_color=SOFT_BLUE, accent=NAVY, body_pt=16)
    add_card(s12, 6.8, 1.45, 5.85, 4.2, "Planned Next Steps", [
        ("Model M3 (Constipation):", "Add constipation & Bristol stool chart covariates to separate transit-time effects."),
        ("Full 116-Metabolite GEM Screen:", "Expand HC3 testing to dopamine, serotonin, kynurenine, and bile acids."),
        ("External 16S Validation:", "Test ML signatures on an independent cohort (e.g., PRJNA601994)."),
    ], fill_color=SOFT_TEAL, accent=TEAL, body_pt=16)

    thank = s12.shapes.add_textbox(Inches(0.65), Inches(5.95), Inches(12.0), Inches(0.75))
    ttf = thank.text_frame
    tp = ttf.paragraphs[0]
    tp.alignment = PP_ALIGN.CENTER
    tr = tp.add_run()
    tr.text = "Thank You!  —  Questions & Discussion Welcome"
    tr.font.name = FONT_FAMILY
    tr.font.size = Pt(22)
    tr.font.bold = True
    tr.font.color.rgb = NAVY
    set_notes(s12, "In conclusion, we built a reproducible multi-layer workflow connecting 16S, shotgun metagenomics, and metabolic modeling. Thank you for your attention; I am ready for questions.")

    os.makedirs(os.path.dirname(OUT_PPTX), exist_ok=True)
    prs.save(OUT_PPTX)
    print(f"Successfully generated: {OUT_PPTX} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build_deck()
