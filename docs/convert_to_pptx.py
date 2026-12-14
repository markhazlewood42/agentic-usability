#!/usr/bin/env python3
"""Convert the Agent Usability Heuristics HTML presentation to PPTX."""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# Theme colors (matching the HTML terminal-green theme)
BG_PRIMARY = RGBColor(0x0D, 0x11, 0x17)
CARD_BG = RGBColor(0x16, 0x1B, 0x22)
TEXT_PRIMARY = RGBColor(0xE6, 0xED, 0xF3)
TEXT_SECONDARY = RGBColor(0x8B, 0x94, 0x9E)
TEXT_MUTED = RGBColor(0x48, 0x4F, 0x58)
ACCENT = RGBColor(0x39, 0xD3, 0x53)
ACCENT_DIM = RGBColor(0x1A, 0x5C, 0x28)
DO_GREEN = RGBColor(0x39, 0xD3, 0x53)
DONT_RED = RGBColor(0xF8, 0x55, 0x49)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
CANDIDATE_AMBER = RGBColor(0xE3, 0xB3, 0x41)

SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)


def set_slide_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_shape(slide, left, top, width, height, fill_color=None, border_color=None, border_width=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color or CARD_BG
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = border_width or Pt(1)
    else:
        shape.line.fill.background()
    # Minimal rounding
    shape.adjustments[0] = 0.02
    return shape


def add_text_box(slide, left, top, width, height):
    return slide.shapes.add_textbox(left, top, width, height)


def set_text(tf, text, font_size=18, color=TEXT_PRIMARY, bold=False, font_name="Calibri", alignment=PP_ALIGN.LEFT):
    tf.clear()
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = alignment
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.name = font_name
    return p


def add_paragraph(tf, text, font_size=18, color=TEXT_PRIMARY, bold=False, font_name="Calibri",
                   space_before=Pt(0), space_after=Pt(0), alignment=PP_ALIGN.LEFT):
    p = tf.add_paragraph()
    p.alignment = alignment
    p.space_before = space_before
    p.space_after = space_after
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.name = font_name
    return p


def add_rich_paragraph(tf, segments, font_size=18, space_before=Pt(0), space_after=Pt(0), alignment=PP_ALIGN.LEFT):
    """Add a paragraph with mixed formatting. segments = [(text, color, bold), ...]"""
    p = tf.add_paragraph()
    p.alignment = alignment
    p.space_before = space_before
    p.space_after = space_after
    for text, color, bold in segments:
        run = p.add_run()
        run.text = text
        run.font.size = Pt(font_size)
        run.font.color.rgb = color
        run.font.bold = bold
        run.font.name = "Calibri"
    return p


def add_bullet(tf, text, font_size=16, color=TEXT_PRIMARY, bold_prefix=None, level=0):
    p = tf.add_paragraph()
    p.level = level
    p.space_before = Pt(6)
    p.space_after = Pt(4)
    if bold_prefix:
        run = p.add_run()
        run.text = bold_prefix
        run.font.size = Pt(font_size)
        run.font.color.rgb = color
        run.font.bold = True
        run.font.name = "Calibri"
        run = p.add_run()
        run.text = text
        run.font.size = Pt(font_size)
        run.font.color.rgb = color
        run.font.bold = False
        run.font.name = "Calibri"
    else:
        run = p.add_run()
        run.text = text
        run.font.size = Pt(font_size)
        run.font.color.rgb = color
        run.font.bold = False
        run.font.name = "Calibri"
    return p


def add_accent_line(slide, left, top, width):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, Pt(3))
    shape.fill.solid()
    shape.fill.fore_color.rgb = ACCENT
    shape.line.fill.background()
    return shape


def add_section_number(slide, num_text, left, top):
    tb = add_text_box(slide, left, top, Inches(1), Inches(0.5))
    set_text(tb.text_frame, num_text, font_size=14, color=ACCENT, font_name="Consolas")
    return tb


def make_heuristic_card(slide, left, top, width, h_num, h_name, h_rule, do_text, dont_text):
    card_height = Inches(1.9)
    card = add_shape(slide, left, top, width, card_height, fill_color=CARD_BG, border_color=ACCENT_DIM, border_width=Pt(1))

    # Header area
    tb = add_text_box(slide, left + Inches(0.3), top + Inches(0.15), width - Inches(0.6), Inches(0.4))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = h_num + "  "
    run.font.size = Pt(16)
    run.font.color.rgb = ACCENT
    run.font.bold = True
    run.font.name = "Consolas"
    run = p.add_run()
    run.text = h_name
    run.font.size = Pt(16)
    run.font.color.rgb = TEXT_PRIMARY
    run.font.bold = True
    run.font.name = "Calibri"

    # Rule text
    tb2 = add_text_box(slide, left + Inches(0.3), top + Inches(0.55), width * 0.45, Inches(1.2))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    set_text(tf2, h_rule, font_size=13, color=TEXT_SECONDARY)

    # Do / Don't
    do_left = left + width * 0.48
    do_width = width * 0.50
    tb3 = add_text_box(slide, do_left, top + Inches(0.55), do_width, Inches(1.2))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    p = tf3.paragraphs[0]
    run = p.add_run()
    run.text = "Do  "
    run.font.size = Pt(12)
    run.font.color.rgb = DO_GREEN
    run.font.bold = True
    run.font.name = "Calibri"
    run = p.add_run()
    run.text = do_text
    run.font.size = Pt(12)
    run.font.color.rgb = TEXT_SECONDARY
    run.font.name = "Calibri"

    add_rich_paragraph(tf3, [
        ("Don't  ", DONT_RED, True),
        (dont_text, TEXT_SECONDARY, False),
    ], font_size=12, space_before=Pt(8))

    return card_height


def make_candidate_card(slide, left, top, width, h_num, h_name, rule_text, example_text):
    card_height = Inches(2.0)
    card = add_shape(slide, left, top, width, card_height, fill_color=CARD_BG, border_color=RGBColor(0x5A, 0x4A, 0x1A), border_width=Pt(1))

    # Header
    tb = add_text_box(slide, left + Inches(0.3), top + Inches(0.15), width - Inches(1.5), Inches(0.4))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = h_num + "  "
    run.font.size = Pt(16)
    run.font.color.rgb = CANDIDATE_AMBER
    run.font.bold = True
    run.font.name = "Consolas"
    run = p.add_run()
    run.text = h_name
    run.font.size = Pt(16)
    run.font.color.rgb = TEXT_PRIMARY
    run.font.bold = True
    run.font.name = "Calibri"

    # Candidate badge
    badge = add_shape(slide, left + width - Inches(1.4), top + Inches(0.15), Inches(1.1), Inches(0.3),
                       fill_color=RGBColor(0x3A, 0x2F, 0x10), border_color=CANDIDATE_AMBER, border_width=Pt(1))
    badge.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    run = badge.text_frame.paragraphs[0].add_run()
    run.text = "Candidate"
    run.font.size = Pt(10)
    run.font.color.rgb = CANDIDATE_AMBER
    run.font.bold = True
    run.font.name = "Calibri"

    # Rule
    tb2 = add_text_box(slide, left + Inches(0.3), top + Inches(0.55), width - Inches(0.6), Inches(0.6))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    set_text(tf2, rule_text, font_size=14, color=TEXT_PRIMARY)

    # Example
    tb3 = add_text_box(slide, left + Inches(0.3), top + Inches(1.2), width - Inches(0.6), Inches(0.7))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    set_text(tf3, example_text, font_size=12, color=TEXT_SECONDARY)

    return card_height


# ────────────────────────────────────────────────
# Build the presentation
# ────────────────────────────────────────────────

prs = Presentation()
prs.slide_width = SLIDE_WIDTH
prs.slide_height = SLIDE_HEIGHT
blank_layout = prs.slide_layouts[6]  # blank

MARGIN_L = Inches(1.0)
MARGIN_T = Inches(0.8)
CONTENT_W = Inches(11.333)


# === SLIDE 1: TITLE ===
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_PRIMARY)
add_accent_line(slide, Inches(1), Inches(2.5), Inches(2))
tb = add_text_box(slide, Inches(1), Inches(2.7), Inches(10), Inches(1.5))
set_text(tb.text_frame, "Agent usability heuristics", font_size=44, color=TEXT_PRIMARY, bold=True)
tb = add_text_box(slide, Inches(1), Inches(4.2), Inches(9), Inches(1))
set_text(tb.text_frame, "What makes an API or CLI easier or harder for an agent to reason about and use effectively?",
         font_size=20, color=TEXT_SECONDARY)
tb = add_text_box(slide, Inches(1), Inches(5.5), Inches(8), Inches(0.8))
tf = tb.text_frame
p = tf.paragraphs[0]
run = p.add_run()
run.text = "For feedback"
run.font.size = Pt(14)
run.font.color.rgb = ACCENT
run.font.name = "Calibri"
run = p.add_run()
run.text = "  ·  v0  ·  May 2026"
run.font.size = Pt(14)
run.font.color.rgb = TEXT_MUTED
run.font.name = "Calibri"
add_paragraph(tf, "Mark Hazlewood  ·  Staff Product Designer  ·  Developer Product Group",
              font_size=14, color=TEXT_MUTED, space_before=Pt(4))


# === SLIDE 2: WHY NOW ===
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_PRIMARY)
add_section_number(slide, "01", MARGIN_L, MARGIN_T)
tb = add_text_box(slide, MARGIN_L, MARGIN_T + Inches(0.4), CONTENT_W, Inches(0.6))
set_text(tb.text_frame, "Why now", font_size=32, color=TEXT_PRIMARY, bold=True)

card = add_shape(slide, MARGIN_L, Inches(2.0), CONTENT_W, Inches(4.5))
tb = add_text_box(slide, MARGIN_L + Inches(0.4), Inches(2.2), CONTENT_W - Inches(0.8), Inches(4.0))
tf = tb.text_frame
tf.word_wrap = True
set_text(tf, "• APIs and CLIs have always had human and programmatic consumers. Agents are a new kind of programmatic consumer with distinct requirements: stateless per-session, non-deterministic reasoning, token-bounded context, no fallback to docs or teammates.",
         font_size=16, color=TEXT_PRIMARY)
add_paragraph(tf, "", font_size=8)
add_paragraph(tf, "• Platforms are committing to full API parity. Every product capability needs an API surface. The design quality of those surfaces now directly affects agent reliability.",
              font_size=16, color=TEXT_PRIMARY, space_before=Pt(12))
add_paragraph(tf, "", font_size=8)
add_paragraph(tf, "• Nielsen wrote usability heuristics for humans in 1994. No equivalent exists for agents. This is a first draft.",
              font_size=16, color=TEXT_PRIMARY, space_before=Pt(12))


# === SLIDE 3: THE SURFACE HIERARCHY ===
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_PRIMARY)
add_section_number(slide, "02", MARGIN_L, MARGIN_T)
tb = add_text_box(slide, MARGIN_L, MARGIN_T + Inches(0.4), CONTENT_W, Inches(0.6))
set_text(tb.text_frame, "The surface hierarchy", font_size=32, color=TEXT_PRIMARY, bold=True)

card = add_shape(slide, MARGIN_L, Inches(2.0), CONTENT_W, Inches(4.8))
tb = add_text_box(slide, MARGIN_L + Inches(0.4), Inches(2.2), CONTENT_W - Inches(0.8), Inches(4.4))
tf = tb.text_frame
tf.word_wrap = True
bullets = [
    "APIs and CLIs are the primary agent-facing surfaces. MCP is a governed transport layer for multi-tenant production scenarios (OAuth, audit, compliance).",
    "CLI is 4-35x more token-efficient than MCP for equivalent operations (Reinhard, ScaleKit, Firecrawl, 2026).",
    "~100% CLI reliability vs ~72% for MCP. LLMs know --help, exit codes, and pipes from training data. Native affordance vs learned protocol.",
    "MCP's one usability edge: structured JSON-RPC error format. Better than CLI's ad-hoc exit codes.",
    "Every major AI lab shipped terminal-native runtimes (Claude Code, Codex CLI, Gemini CLI), not MCP-native ones.",
]
set_text(tf, "• " + bullets[0], font_size=15, color=TEXT_PRIMARY)
for b in bullets[1:]:
    add_paragraph(tf, "• " + b, font_size=15, color=TEXT_PRIMARY, space_before=Pt(12))


# === SLIDE 4: TWO FAILURE MODES ===
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_PRIMARY)
add_section_number(slide, "03", MARGIN_L, MARGIN_T)
tb = add_text_box(slide, MARGIN_L, MARGIN_T + Inches(0.4), CONTENT_W, Inches(0.6))
set_text(tb.text_frame, "Two failure modes", font_size=32, color=TEXT_PRIMARY, bold=True)

tb = add_text_box(slide, MARGIN_L, Inches(1.8), CONTENT_W, Inches(0.5))
set_text(tb.text_frame, "The research question splits into two halves. Agent failure modes cluster differently across each.",
         font_size=16, color=TEXT_SECONDARY)

# Left box: Reason-about
box_w = Inches(5.4)
box_h = Inches(4.0)
left_card = add_shape(slide, MARGIN_L, Inches(2.5), box_w, box_h, border_color=ACCENT_DIM, border_width=Pt(1))

tb = add_text_box(slide, MARGIN_L + Inches(0.3), Inches(2.65), box_w - Inches(0.6), Inches(0.4))
set_text(tb.text_frame, "Reason-about", font_size=20, color=ACCENT, bold=True)
tb = add_text_box(slide, MARGIN_L + Inches(0.3), Inches(3.1), box_w - Inches(0.6), Inches(0.5))
set_text(tb.text_frame, "Predict the surface before calling it. Failures: picking the wrong tool, hallucinating the shape.",
         font_size=13, color=TEXT_SECONDARY)
tb = add_text_box(slide, MARGIN_L + Inches(0.3), Inches(3.7), box_w - Inches(0.6), Inches(2.5))
tf = tb.text_frame
tf.word_wrap = True
for h_num, h_name in [("H1", "Discoverability"), ("H2", "Predictable shapes"),
                        ("H3", "Self-describing surface"), ("H4", "Naming as IA")]:
    add_rich_paragraph(tf, [
        (h_num + "  ", ACCENT, True),
        (h_name, TEXT_PRIMARY, False),
    ], font_size=16, space_before=Pt(8))

# Right box: Use-effectively
right_left = MARGIN_L + box_w + Inches(0.533)
right_card = add_shape(slide, right_left, Inches(2.5), box_w, box_h, border_color=ACCENT_DIM, border_width=Pt(1))

tb = add_text_box(slide, right_left + Inches(0.3), Inches(2.65), box_w - Inches(0.6), Inches(0.4))
set_text(tb.text_frame, "Use-effectively", font_size=20, color=ACCENT, bold=True)
tb = add_text_box(slide, right_left + Inches(0.3), Inches(3.1), box_w - Inches(0.6), Inches(0.5))
set_text(tb.text_frame, "Act on the surface and recover well. Failures: runtime errors, retry storms, scope mismatches, trust gaps.",
         font_size=13, color=TEXT_SECONDARY)
tb = add_text_box(slide, right_left + Inches(0.3), Inches(3.7), box_w - Inches(0.6), Inches(2.5))
tf = tb.text_frame
tf.word_wrap = True
for h_num, h_name in [("H5", "Machine-actionable errors"), ("H6", "Composability"),
                        ("H7", "Idempotency"), ("H8", "Token economy"),
                        ("H9", "Scoped intent"), ("H10", "Observability")]:
    add_rich_paragraph(tf, [
        (h_num + "  ", ACCENT, True),
        (h_name, TEXT_PRIMARY, False),
    ], font_size=16, space_before=Pt(8))


# === SLIDES 5-9: HEURISTIC PAIRS ===
heuristic_slides = [
    ("04", "Reason-about: H1 + H2", [
        ("H1", "Discoverability without trial and error",
         "The agent finds the right capability from a description of intent, not by trying things until something works.",
         "Agent finds the right tool from intent on first try. Clear, non-overlapping names.",
         "Two endpoints with overlapping names. Agent guesses wrong, retries. Expensive in tokens, dangerous in side effects."),
        ("H2", "Predictable shapes",
         "Inputs and outputs are typed, deterministic, and consistent. The same concept has the same shape everywhere.",
         "Same contact shape in list and get-by-id responses. Consistent pagination, date formats, ID fields.",
         "Pagination differs between resources. Date formats vary. id vs objectId vs vid."),
    ]),
    ("04", "Reason-about: H3 + H4", [
        ("H3", "Self-describing surface",
         "Every endpoint or tool returns enough metadata to be understood without out-of-band documentation.",
         "Schema + examples + annotations inline. Agent understands cold.",
         "MCP tool description is a one-liner. Agent needs docs it can't access to use the tool."),
        ("H4", "Naming as IA",
         "Names carry meaning. Similar things are named similarly. The lexicon agents see matches the lexicon humans see in docs.",
         "Names match intent. Similar things named similarly (git's subcommand model). ToolTweak (2025): tool names influence agent selection more than descriptions.",
         "Same concept has three names. Internal jargon leaks into public names."),
    ]),
    ("05", "Use-effectively: H5 + H6", [
        ("H5", "Machine-actionable errors",
         'Errors are typed, coded, and include structured recovery info. An error is a second-chance prompt: the input to the agent\'s next decision.',
         '"Which field, what\'s valid, where are docs." Structured errors enable ~100% recovery.',
         '500 with string body "Sorry, that didn\'t work." Agent retries blindly or hallucinates a fix.'),
        ("H6", "Composability",
         "Outputs of one operation match inputs of related operations without translation.",
         "Output of list flows directly into input of get (same ID shape).",
         "List returns IDs one way, get wants them another way. Agent reshapes data between calls."),
    ]),
    ("05", "Use-effectively: H7 + H8", [
        ("H7", "Idempotency and safe retry",
         "Operations declare their idempotency. Agents can retry on failure without guessing at side effects.",
         "Declare which operations are safe to retry. Support idempotency keys.",
         "POST that's actually upsert, not documented. Stochastic retry + non-idempotent operations compounds uncertainty."),
        ("H8", "Token economy",
         "Responses are lean by default, expandable on request. No mandatory bloat.",
         "Lean responses by default. Field selection, sparse pagination.",
         "50-field object when the agent needed two. Taxation by API design. CLI is 4-35x more efficient than MCP."),
    ]),
    ("05", "Use-effectively: H9 + H10", [
        ("H9", "Scoped intent",
         "Authorization is granular and intelligible up front. The agent knows what it's allowed to do before it tries.",
         "Agent queries its own scopes upfront in machine-readable form.",
         "Generic 403 mid-flow with no hint which scope is missing. A 403 mid-flow is a usability failure."),
        ("H10", "Observability and audit",
         "Every agent action is traceable, attributable, and visible to the customer in real time.",
         "Per-agent attribution in audit logs. Customer-facing activity feed.",
         "Agent actions indistinguishable from user actions. One mistake propagates fast with no trail."),
    ]),
]

for sec_num, title, heuristics in heuristic_slides:
    slide = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide, BG_PRIMARY)
    add_section_number(slide, sec_num, MARGIN_L, MARGIN_T)
    tb = add_text_box(slide, MARGIN_L, MARGIN_T + Inches(0.4), CONTENT_W, Inches(0.6))
    set_text(tb.text_frame, title, font_size=32, color=TEXT_PRIMARY, bold=True)

    y = Inches(1.8)
    for h_num, h_name, h_rule, do_t, dont_t in heuristics:
        h = make_heuristic_card(slide, MARGIN_L, y, CONTENT_W, h_num, h_name, h_rule, do_t, dont_t)
        y += h + Inches(0.2)


# === SLIDE 10: CORE CONCEPTS ===
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_PRIMARY)
add_section_number(slide, "06", MARGIN_L, MARGIN_T)
tb = add_text_box(slide, MARGIN_L, MARGIN_T + Inches(0.4), CONTENT_W, Inches(0.6))
set_text(tb.text_frame, "Core concepts", font_size=32, color=TEXT_PRIMARY, bold=True)

concepts = [
    ("Schema-as-prompt",
     'Every field name and type in a tool schema is consumed as natural language. The contract is a prompt fragment. There is no separation between "API contract" and "instructions to the model."'),
    ("Error as second-chance prompt",
     "Errors are input to the agent's next decision. Structured errors enable ~100% recovery. A 500 with a string body forces blind retry or hallucination."),
    ("pass^k reliability",
     "From τ-bench: probability the agent succeeds consistently across k attempts. Frontier agents: pass^1 ~50%, pass^8 <25%. The gap is the reliability tax, much of it from interface ambiguity."),
    ("CLI-as-native-affordance",
     "LLMs know --help, exit codes, and pipes from training data. Native affordance vs learned protocol. Every major AI lab shipped a terminal-native runtime."),
]

grid_left = MARGIN_L
grid_top = Inches(1.8)
card_w = Inches(5.5)
card_h = Inches(2.4)
gap = Inches(0.333)

for i, (title, desc) in enumerate(concepts):
    col = i % 2
    row = i // 2
    x = grid_left + col * (card_w + gap)
    y = grid_top + row * (card_h + gap)
    add_shape(slide, x, y, card_w, card_h, border_color=ACCENT_DIM, border_width=Pt(1))
    tb = add_text_box(slide, x + Inches(0.3), y + Inches(0.2), card_w - Inches(0.6), Inches(0.4))
    set_text(tb.text_frame, title, font_size=18, color=ACCENT, bold=True)
    tb = add_text_box(slide, x + Inches(0.3), y + Inches(0.7), card_w - Inches(0.6), card_h - Inches(0.9))
    tf = tb.text_frame
    tf.word_wrap = True
    set_text(tf, desc, font_size=14, color=TEXT_SECONDARY)


# === SLIDE 11: WHERE THIS SITS ===
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_PRIMARY)
add_section_number(slide, "07", MARGIN_L, MARGIN_T)
tb = add_text_box(slide, MARGIN_L, MARGIN_T + Inches(0.4), CONTENT_W, Inches(0.6))
set_text(tb.text_frame, "Where this sits", font_size=32, color=TEXT_PRIMARY, bold=True)

crosswalk = [
    ("Nielsen's 10 (1994)", "Mirror the format. Extend from human GUI to agent-facing surfaces."),
    ("Clarke API-CD (2004)", "Direct academic ancestor. Persona-driven API usability for humans. This does it for agents."),
    ("Anthropic Writing Tools", "Most direct contemporary. This extends with persona conditioning, cross-surface scope (API+CLI+MCP), and governance."),
    ("SWE-agent / ACI", 'Adopt the "Agent-Computer Interface" term. Provide the heuristics for designing a good one.'),
    ("12-Factor Agents", "Application-level analogue. This framework is one layer below: the surface, not the agent app."),
]

card = add_shape(slide, MARGIN_L, Inches(1.9), CONTENT_W, Inches(4.8))

# Table header
y_pos = Inches(2.1)
tb = add_text_box(slide, MARGIN_L + Inches(0.4), y_pos, Inches(3.5), Inches(0.4))
set_text(tb.text_frame, "Framework", font_size=14, color=ACCENT, bold=True)
tb = add_text_box(slide, MARGIN_L + Inches(4.2), y_pos, Inches(6.8), Inches(0.4))
set_text(tb.text_frame, "Relationship", font_size=14, color=ACCENT, bold=True)

# Separator
sep = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, MARGIN_L + Inches(0.4), y_pos + Inches(0.35), CONTENT_W - Inches(0.8), Pt(1))
sep.fill.solid()
sep.fill.fore_color.rgb = ACCENT_DIM
sep.line.fill.background()

y_pos = Inches(2.6)
for framework, relationship in crosswalk:
    tb = add_text_box(slide, MARGIN_L + Inches(0.4), y_pos, Inches(3.5), Inches(0.7))
    set_text(tb.text_frame, framework, font_size=15, color=TEXT_PRIMARY, bold=True)
    tb = add_text_box(slide, MARGIN_L + Inches(4.2), y_pos, Inches(6.8), Inches(0.7))
    set_text(tb.text_frame, relationship, font_size=14, color=TEXT_SECONDARY)
    y_pos += Inches(0.7)


# === SLIDE 12: OPEN DECISIONS ===
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_PRIMARY)
add_section_number(slide, "08", MARGIN_L, MARGIN_T)
tb = add_text_box(slide, MARGIN_L, MARGIN_T + Inches(0.4), CONTENT_W, Inches(0.6))
set_text(tb.text_frame, "Open decisions (where I want your input)", font_size=32, color=TEXT_PRIMARY, bold=True)

decisions = [
    ("Q1. Artifact shape", "Leaning: heuristics + dimensions",
     "Nielsen + Cognitive Dimensions hybrid. Adds academic depth without full HAX ceremony."),
    ("Q2. One rubric or two?", "Leaning: two composable",
     "Human DX + agent DX score on separate axes. Overlap where they overlap."),
    ("Q3. Audience", "Leaning: internal first, then external",
     "Build credibility through real internal use, then publish once pressure-tested."),
    ("Q6. Surface hierarchy", "Decided: APIs + CLIs primary",
     "MCP is a governed transport layer. Token efficiency, reliability, and training-data alignment all point one direction."),
]

dec_w = Inches(5.5)
dec_h = Inches(2.2)
dec_gap = Inches(0.333)
dec_top = Inches(1.9)

for i, (q_title, leaning, detail) in enumerate(decisions):
    col = i % 2
    row = i // 2
    x = MARGIN_L + col * (dec_w + dec_gap)
    y = dec_top + row * (dec_h + dec_gap)
    add_shape(slide, x, y, dec_w, dec_h, border_color=ACCENT_DIM, border_width=Pt(1))
    tb = add_text_box(slide, x + Inches(0.3), y + Inches(0.2), dec_w - Inches(0.6), Inches(0.4))
    set_text(tb.text_frame, q_title, font_size=18, color=TEXT_PRIMARY, bold=True)

    is_decided = "Decided" in leaning
    leaning_color = TEXT_PRIMARY if is_decided else ACCENT
    tb = add_text_box(slide, x + Inches(0.3), y + Inches(0.7), dec_w - Inches(0.6), Inches(0.4))
    set_text(tb.text_frame, leaning, font_size=14, color=leaning_color, bold=False, font_name="Consolas")

    tb = add_text_box(slide, x + Inches(0.3), y + Inches(1.2), dec_w - Inches(0.6), Inches(0.8))
    tf = tb.text_frame
    tf.word_wrap = True
    set_text(tf, detail, font_size=13, color=TEXT_MUTED)


# === SLIDE 13: ROADMAP ===
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_PRIMARY)
add_section_number(slide, "09", MARGIN_L, MARGIN_T)
tb = add_text_box(slide, MARGIN_L, MARGIN_T + Inches(0.4), CONTENT_W, Inches(0.6))
set_text(tb.text_frame, "Roadmap", font_size=32, color=TEXT_PRIMARY, bold=True)

card = add_shape(slide, MARGIN_L, Inches(1.9), CONTENT_W, Inches(5.0))

phases = [
    ("Phase 1", "Heuristics stabilize", "In progress",
     "v0 to v1 iteration. Add candidate heuristics. Pressure-test against real surfaces. Annotated bibliography, crosswalk, and concepts glossary done."),
    ("Phase 2", "Scorecard / rubric", "Next",
     "Must / Should / Nice rubric per heuristic. Evaluate a real API, CLI surface, and MCP tool."),
    ("Phase 3", "Worked examples", "Planned",
     "Apply the rubric to a well-known API surface. Document findings as a case study."),
    ("Phase 4", "Share", "Planned",
     "Internal readout to leadership and API Council. Possibly external: short paper or post if the framework lands well."),
]

y_pos = Inches(2.2)
for phase_num, phase_title, status, desc in phases:
    # Phase badge
    tb = add_text_box(slide, MARGIN_L + Inches(0.4), y_pos, Inches(1.2), Inches(0.4))
    set_text(tb.text_frame, phase_num, font_size=14, color=ACCENT, bold=True, font_name="Consolas")

    # Title + status
    tb = add_text_box(slide, MARGIN_L + Inches(1.8), y_pos, Inches(8), Inches(0.4))
    tf = tb.text_frame
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = phase_title + "  "
    run.font.size = Pt(18)
    run.font.color.rgb = TEXT_PRIMARY
    run.font.bold = True
    run.font.name = "Calibri"
    status_color = ACCENT if status == "In progress" else TEXT_MUTED
    run = p.add_run()
    run.text = status
    run.font.size = Pt(12)
    run.font.color.rgb = status_color
    run.font.name = "Calibri"

    # Description
    tb = add_text_box(slide, MARGIN_L + Inches(1.8), y_pos + Inches(0.4), Inches(8.5), Inches(0.6))
    tf = tb.text_frame
    tf.word_wrap = True
    set_text(tf, desc, font_size=14, color=TEXT_SECONDARY)

    y_pos += Inches(1.15)


# === SLIDE 14: REFERENCES (1/2) ===
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_PRIMARY)
add_section_number(slide, "10", MARGIN_L, MARGIN_T)
tb = add_text_box(slide, MARGIN_L, MARGIN_T + Inches(0.4), CONTENT_W, Inches(0.6))
set_text(tb.text_frame, "References (1/2)", font_size=32, color=TEXT_PRIMARY, bold=True)

card = add_shape(slide, MARGIN_L, Inches(1.9), CONTENT_W, Inches(5.0))

refs_1 = [
    "1.  Yang et al. (2024). SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering. NeurIPS 2024. Coins \"ACI,\" shows interface design alone lifts task success.",
    "2.  Anthropic. Writing Effective Tools for AI Agents. Eight principles for tool design. Most direct competing artifact.",
    "3.  Yao et al. (2024). τ-bench: Benchmarking Tool-Agent-User Interaction. Introduces pass^k. Frontier agents succeed <50% consistently.",
    "4.  Nielsen, J. (1994). Enhancing the Explanatory Power of Usability Heuristics. The derivation method (factor analysis of 249 problems) is the credibility template.",
    "5.  Clarke, S. (2004). Describing and Measuring API Usability with Cognitive Dimensions. Persona-driven API usability at Microsoft Research.",
    "6.  Bloch, J. (2006). How to Design a Good API and Why It Matters. \"Every API is a little language.\" Agents read that language as a prompt.",
    "7.  Anthropic. Code Execution with MCP. Agent usability as a system architecture choice.",
]

tb = add_text_box(slide, MARGIN_L + Inches(0.4), Inches(2.1), CONTENT_W - Inches(0.8), Inches(4.6))
tf = tb.text_frame
tf.word_wrap = True
set_text(tf, refs_1[0], font_size=13, color=TEXT_SECONDARY)
for ref in refs_1[1:]:
    add_paragraph(tf, ref, font_size=13, color=TEXT_SECONDARY, space_before=Pt(10))


# === SLIDE 15: REFERENCES (2/2) ===
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_PRIMARY)
add_section_number(slide, "10", MARGIN_L, MARGIN_T)
tb = add_text_box(slide, MARGIN_L, MARGIN_T + Inches(0.4), CONTENT_W, Inches(0.6))
set_text(tb.text_frame, "References (2/2)", font_size=32, color=TEXT_PRIMARY, bold=True)

card = add_shape(slide, MARGIN_L, Inches(1.9), CONTENT_W, Inches(4.5))

refs_2 = [
    "8.   Horthy, D. 12-Factor Agents. Application-level reliability principles. This framework is one layer below.",
    "9.   Luo et al. (2025). MCP-Universe: Benchmarking LLMs with Real-World MCP Servers. Frontier models score 33-44% on MCP tasks.",
    "10.  Willison, S. The Lethal Trifecta for AI Agents. Private data + untrusted content + external comms = structural exfiltration risk.",
    "11.  Haldar, V. (2025). Unix Was a Love Letter to Agents. Unix philosophy maps cleanly to agent decomposition. Foundation for CLI-as-agent-surface.",
    "12.  Reinhard, J. (2026). CLI Tools vs MCP: Better AI Agents With Less Context. CLI is 35x more token-efficient than MCP.",
    "13.  ScaleKit (2026). MCP vs CLI for AI Agents. CLI for usability, MCP for governance. Informs the hybrid surface model.",
]

tb = add_text_box(slide, MARGIN_L + Inches(0.4), Inches(2.1), CONTENT_W - Inches(0.8), Inches(4.0))
tf = tb.text_frame
tf.word_wrap = True
set_text(tf, refs_2[0], font_size=13, color=TEXT_SECONDARY)
for ref in refs_2[1:]:
    add_paragraph(tf, ref, font_size=13, color=TEXT_SECONDARY, space_before=Pt(10))


# === SLIDE 16: CANDIDATES H11 + H12 ===
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_PRIMARY)
add_section_number(slide, "A1", MARGIN_L, MARGIN_T)
tb = add_text_box(slide, MARGIN_L, MARGIN_T + Inches(0.4), CONTENT_W, Inches(0.6))
set_text(tb.text_frame, "Candidate heuristics (not yet adopted)", font_size=32, color=TEXT_PRIMARY, bold=True)

y = Inches(1.8)
h = make_candidate_card(slide, MARGIN_L, y, CONTENT_W, "H11", "Versioning legibility",
    "Surface versions and breaking changes are declared in machine-readable form. Agents detect drift before it produces wrong behavior.",
    "Humans pin versions and follow upgrade guides. Agents discover drift through failure. The surface must declare its version so the agent can detect when expectations no longer match.")
y += h + Inches(0.3)
make_candidate_card(slide, MARGIN_L, y, CONTENT_W, "H12", "Documentation as agent-readable surface",
    "Documentation is structured, addressable, and consumable by agents at runtime.",
    "H3 covers what the surface itself returns. H12 covers the broader docs corpus (examples, recipes, conceptual docs) as a separate addressable surface. The existence of llms.txt and MCP prompts means docs-for-agents is a distinct design surface.")


# === SLIDE 17: CANDIDATES H13 + H14 ===
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_PRIMARY)
add_section_number(slide, "A2", MARGIN_L, MARGIN_T)
tb = add_text_box(slide, MARGIN_L, MARGIN_T + Inches(0.4), CONTENT_W, Inches(0.6))
set_text(tb.text_frame, "Candidate heuristics (continued)", font_size=32, color=TEXT_PRIMARY, bold=True)

y = Inches(1.8)
h = make_candidate_card(slide, MARGIN_L, y, CONTENT_W, "H13", "Trust boundaries are legible",
    "Trust boundaries between user data, untrusted content, and external comms are visible to both agent and human in the loop.",
    "H9 covers scoped authority. H10 covers post-hoc audit. H13 covers boundary legibility: does the agent know when it's about to mix tainted content with sensitive data? H9 + H13 overlap is a known tension. Whether they merge or stay separate is a v1 decision.")
y += h + Inches(0.3)
make_candidate_card(slide, MARGIN_L, y, CONTENT_W, "H14", "Stateful interactions are explicit",
    "Any state held by the surface is declared, queryable, and resettable.",
    "The current heuristics assume request/response. Surfaces with sessions, long-running tool calls, or async work have different rules for idempotency, errors mid-stream, and token cost over a session. Likely a v1 addition.")


# === SLIDE 18: CLOSING ===
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_PRIMARY)
add_accent_line(slide, Inches(1), Inches(2.5), Inches(2))
tb = add_text_box(slide, Inches(1), Inches(2.7), Inches(10), Inches(1))
set_text(tb.text_frame, "Feedback welcome", font_size=36, color=TEXT_PRIMARY, bold=True)
tb = add_text_box(slide, Inches(1), Inches(3.8), Inches(8), Inches(1))
tf = tb.text_frame
tf.word_wrap = True
set_text(tf, "This is a working draft. The heuristics, the clustering, the open decisions, and the shape of the final artifact are all on the table.",
         font_size=18, color=TEXT_SECONDARY)
tb = add_text_box(slide, Inches(1), Inches(5.2), Inches(8), Inches(1))
tf = tb.text_frame
p = tf.paragraphs[0]
run = p.add_run()
run.text = "Mark Hazlewood  ·  "
run.font.size = Pt(14)
run.font.color.rgb = TEXT_MUTED
run.font.name = "Calibri"
run = p.add_run()
run.text = "mhazlewood@hubspot.com"
run.font.size = Pt(14)
run.font.color.rgb = ACCENT
run.font.name = "Calibri"
add_paragraph(tf, "github.com/markhazlewood42/agentic-usability", font_size=14, color=ACCENT, space_before=Pt(6))


# ────────────────────────────────────────────────
# Save
# ────────────────────────────────────────────────
output_path = "/Users/mhazlewood/home-base/personal-projects/agentic-usability/docs/agent-usability-heuristics.pptx"
prs.save(output_path)
print(f"Saved: {output_path}")
print(f"Slides: {len(prs.slides)}")
