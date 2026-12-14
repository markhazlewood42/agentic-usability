#!/usr/bin/env python3
"""Generate 10 heuristic slides (one per heuristic) with terminal examples and citation links."""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

# Theme colors
BG_PRIMARY = RGBColor(0x0D, 0x11, 0x17)
TERMINAL_BG = RGBColor(0x00, 0x00, 0x00)
TEXT_PRIMARY = RGBColor(0xE6, 0xED, 0xF3)
TEXT_SECONDARY = RGBColor(0x8B, 0x94, 0x9E)
TEXT_MUTED = RGBColor(0x48, 0x4F, 0x58)
ACCENT = RGBColor(0x39, 0xD3, 0x53)
ACCENT_DIM = RGBColor(0x1A, 0x5C, 0x28)
DO_GREEN = RGBColor(0x39, 0xD3, 0x53)
DONT_RED = RGBColor(0xF8, 0x55, 0x49)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)
MARGIN_L = Inches(0.8)
CONTENT_W = Inches(11.733)

FONT_BODY = "Calibri"
FONT_MONO = "Consolas"


def set_slide_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_shape(slide, left, top, width, height, fill_color=None, border_color=None, border_width=None, rounding=0.02):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color or BG_PRIMARY
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = border_width or Pt(1)
    else:
        shape.line.fill.background()
    shape.adjustments[0] = rounding
    return shape


def add_text_box(slide, left, top, width, height):
    return slide.shapes.add_textbox(left, top, width, height)


def set_text(tf, text, font_size=18, color=TEXT_PRIMARY, bold=False, font_name=FONT_BODY):
    tf.clear()
    tf.word_wrap = True
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.name = font_name
    return p


def add_hyperlink_text(slide, left, top, width, height, prefix_text, link_text, url):
    """Add a text box with a prefix and a hyperlinked portion."""
    tb = add_text_box(slide, left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT

    # Prefix (non-linked)
    run = p.add_run()
    run.text = prefix_text
    run.font.size = Pt(10)
    run.font.color.rgb = TEXT_MUTED
    run.font.name = FONT_BODY

    # Hyperlinked portion — force white + underline to override theme link color
    run2 = p.add_run()
    run2.text = link_text
    run2.font.size = Pt(10)
    run2.font.color.rgb = WHITE
    run2.font.underline = True
    run2.font.name = FONT_BODY
    run2.hyperlink.address = url


def add_terminal_block(slide, left, top, width, label, label_color, code_text):
    """Add a black terminal block with label and white monospace code. Returns height used."""
    lines = code_text.split("\n")
    line_count = len(lines)
    height = Inches(0.42 + line_count * 0.22)

    add_shape(slide, left, top, width, height,
              fill_color=TERMINAL_BG, border_color=None, rounding=0.01)

    tb = add_text_box(slide, left + Inches(0.2), top + Inches(0.1), width - Inches(0.4), height - Inches(0.15))
    tf = tb.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.space_before = Pt(0)
    p.space_after = Pt(3)
    run = p.add_run()
    run.text = label
    run.font.size = Pt(10)
    run.font.color.rgb = label_color
    run.font.bold = True
    run.font.name = FONT_BODY

    for line in lines:
        p = tf.add_paragraph()
        p.space_before = Pt(1)
        p.space_after = Pt(1)
        run = p.add_run()
        run.text = line
        run.font.size = Pt(11)
        run.font.color.rgb = WHITE
        run.font.name = FONT_MONO

    return height


def make_heuristic_slide(prs, blank_layout, section_num, cluster_label,
                         h_num, h_name, h_rule, do_text, dont_text,
                         cite_prefix, cite_text, cite_url):
    """Build a full slide for one heuristic."""
    slide = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide, BG_PRIMARY)

    # Section number + cluster label
    tb = add_text_box(slide, MARGIN_L, Inches(0.5), Inches(1), Inches(0.35))
    set_text(tb.text_frame, section_num, font_size=13, color=ACCENT, font_name=FONT_MONO)

    tb = add_text_box(slide, MARGIN_L + Inches(0.8), Inches(0.5), Inches(3), Inches(0.35))
    set_text(tb.text_frame, cluster_label, font_size=13, color=TEXT_SECONDARY, font_name=FONT_BODY)

    # H# + Name
    tb = add_text_box(slide, MARGIN_L, Inches(0.95), CONTENT_W, Inches(0.6))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = h_num + "  "
    run.font.size = Pt(28)
    run.font.color.rgb = ACCENT
    run.font.bold = True
    run.font.name = FONT_MONO
    run = p.add_run()
    run.text = h_name
    run.font.size = Pt(28)
    run.font.color.rgb = TEXT_PRIMARY
    run.font.bold = True
    run.font.name = FONT_BODY

    # Rule text
    tb = add_text_box(slide, MARGIN_L, Inches(1.65), Inches(6), Inches(0.8))
    tf = tb.text_frame
    tf.word_wrap = True
    set_text(tf, h_rule, font_size=14, color=TEXT_SECONDARY)

    # Terminal blocks side by side
    block_width = Inches(5.7)
    block_top = Inches(2.8)
    gap = Inches(0.333)

    add_terminal_block(slide, MARGIN_L, block_top, block_width,
                       "Do", DO_GREEN, do_text)
    add_terminal_block(slide, MARGIN_L + block_width + gap, block_top, block_width,
                       "Don't", DONT_RED, dont_text)

    # Citation at bottom
    add_hyperlink_text(slide, MARGIN_L, Inches(6.9), CONTENT_W, Inches(0.4),
                       cite_prefix, cite_text, cite_url)


# ──────────────────────────────────────────────────
# Heuristic data: 10 entries
# (section_num, cluster, h_num, h_name, h_rule,
#  do_text, dont_text,
#  cite_prefix, cite_text, cite_url)
# ──────────────────────────────────────────────────

heuristics = [
    ("04", "Reason-about",
     "H1", "Discoverability without trial and error",
     "The agent finds the right capability from a description of intent, not by trying things until something works.",
     "$ hs contacts --help\n"
     "COMMANDS:\n"
     "  list     List contacts (with filtering)\n"
     "  get      Get a contact by ID or email\n"
     "  create   Create a new contact\n"
     "  delete   Delete a contact\n"
     "\n"
     "Agent reads subcommand tree, finds the right\n"
     "operation on first try.",
     "$ hs contacts list        → unknown command\n"
     "$ hs crm contacts list    → unknown command\n"
     "$ hs objects contacts list → works\n"
     "\n"
     "Three plausible paths. Agent burns tokens\n"
     "(and possibly side effects) guessing.",
     "See: ", "Yang et al. (2024). SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering.",
     "https://arxiv.org/abs/2405.15793",
    ),

    ("04", "Reason-about",
     "H2", "Predictable shapes",
     "Inputs and outputs are typed, deterministic, and consistent. The same concept has the same shape everywhere.",
     'GET /contacts/123  → { "id": "123", ... }\n'
     'GET /companies/456 → { "id": "456", ... }\n'
     'GET /deals/789     → { "id": "789", ... }\n'
     "\n"
     "Same field name, same type, every resource.\n"
     "Agent writes one parser.",
     'GET /contacts/v1/... → { "vid": 123 }     int\n'
     'GET /crm/v3/...     → { "id": "123" }     string\n'
     'GET /webhooks/...   → { "objectId": 123 }  int\n'
     "\n"
     "Same concept, three names, two types.\n"
     "Agent hallucinates which to use downstream.",
     "See: ", "Bloch, J. (2006). How to Design a Good API and Why It Matters.",
     "https://research.google/pubs/how-to-design-a-good-api-and-why-it-matters/",
    ),

    ("04", "Reason-about",
     "H3", "Self-describing surface",
     "Every endpoint or tool returns enough metadata to be understood without out-of-band documentation.",
     "$ hs contacts create --help\n"
     "  --email     (required, string) Email address\n"
     "  --firstname (string) First name\n"
     "  --lifecycle-stage (enum)\n"
     "      subscriber, lead, opportunity, customer\n"
     "  Example:\n"
     "    hs contacts create --email j@co.com\n"
     "\n"
     "Agent understands the operation cold.",
     "$ hs contacts create --help\n"
     "  Creates a contact.\n"
     "\n"
     "No parameters, no types, no examples.\n"
     "Agent must find docs it may not have\n"
     "access to.",
     "See: ", "Anthropic. Writing Effective Tools for AI Agents.",
     "https://www.anthropic.com/engineering/writing-tools-for-agents",
    ),

    ("04", "Reason-about",
     "H4", "Naming as IA",
     "Names carry meaning. Similar things are named similarly. The lexicon agents see matches the lexicon humans see.",
     "$ hs contacts list\n"
     "$ hs contacts get 123\n"
     "$ hs contacts create\n"
     "$ hs deals list\n"
     "$ hs deals get 456\n"
     "\n"
     "Noun-first, consistent verb set. Agent infers\n"
     "hs {resource} {action} from one example,\n"
     "applies it to every resource.",
     "$ hs list-contacts\n"
     "$ hs get-contact 123\n"
     "$ hs create-contact\n"
     "$ hs all-deals\n"
     "$ hs fetch-deal 456\n"
     "\n"
     "Verb-noun, but verbs drift (list vs all,\n"
     "get vs fetch). Agent can't predict the\n"
     "next command from the pattern.",
     "See: ", "Clarke, S. (2004). Measuring API Usability with the Cognitive Dimensions Framework.",
     "https://www.cl.cam.ac.uk/~afb21/CognitiveDimensions/workshop2005/Clarke_position_paper.pdf",
    ),

    ("05", "Use-effectively",
     "H5", "Machine-actionable errors",
     "Errors are typed, coded, and include structured recovery info. An error is a second-chance prompt: the input to the agent's next decision.",
     "$ hs contacts create --email bad\n"
     "Error (exit 2): VALIDATION_ERROR\n"
     "  Field: email\n"
     '  Message: "bad" is not a valid email.\n'
     "  Hint: Provide a valid email\n"
     "        (e.g. name@example.com)\n"
     "\n"
     "Agent parses, self-corrects in one retry.",
     "$ hs contacts create --email bad\n"
     "Error: Something went wrong. (exit code 1)\n"
     "\n"
     "No field, no category, no recovery path.\n"
     "Agent retries blindly or hallucinates\n"
     "a fix.",
     "See: ", "Yao et al. (2024). τ-bench: Benchmarking Tool-Agent-User Interaction in the Real World.",
     "https://arxiv.org/abs/2406.12045",
    ),

    ("05", "Use-effectively",
     "H6", "Composability",
     "Outputs of one operation match inputs of related operations without translation.",
     "$ hs contacts list --output json \\\n"
     "  | jq '.results[].id' \\\n"
     "  | xargs -I{} hs contacts get {} \\\n"
     "    --output json\n"
     "\n"
     "List output feeds directly into get input.\n"
     "Shapes match. Unix pipes work.",
     '$ hs contacts list   # returns "vid": 123\n'
     "$ hs contacts get 123\n"
     "Error: Contact not found.\n"
     "$ hs contacts get --vid 123\n"
     "\n"
     "Output of one command doesn't fit input\n"
     "of the next. Agent must know the translation.",
     "See: ", "Haldar, V. (2025). Unix Was a Love Letter to Agents.",
     "https://vivekhaldar.com/articles/unix-love-letter-to-agents/",
    ),

    ("05", "Use-effectively",
     "H7", "Idempotency and safe retry",
     "Operations declare their idempotency. Agents can retry on failure without guessing at side effects.",
     "POST /contacts/batch/upsert\n"
     '{ "inputs": [{\n'
     '    "idProperty": "email",\n'
     '    "id": "j@co.com",\n'
     '    "properties": {\n'
     '      "firstname": "Jo" }\n'
     "}] }\n"
     "\n"
     "Retry-safe by design.\n"
     "Same email = same record.",
     "POST /contacts\n"
     '{ "properties": {\n'
     '    "email": "j@co.com",\n'
     '    "firstname": "Jo" } }\n'
     "\n"
     "No idempotency key.\n"
     "Retry on timeout = maybe duplicate.\n"
     "Agent can't know without a follow-up read.",
     "See: ", "Horthy, D. 12-Factor Agents: Design Patterns for Reliable LLM Applications.",
     "https://github.com/humanlayer/12-factor-agents",
    ),

    ("05", "Use-effectively",
     "H8", "Token economy",
     "Responses are lean by default, expandable on request. No mandatory bloat.",
     "$ hs contacts get 123 --output json\n"
     '{"id":"123","email":"j@co.com"}\n'
     "\n"
     "$ hs contacts get 123 --output json \\\n"
     "    --fields id\n"
     '{"id":"123"}\n'
     "\n"
     "Machine-readable, field-selectable.\n"
     "Agent gets exactly what it needs.",
     "$ hs contacts get 123\n"
     "+--------------------------------------+\n"
     "|  Contact: Jo Smith                   |\n"
     "|  Email: j@co.com                     |\n"
     "|  Phone: 555-0123                     |\n"
     "|  Created: May 20, 2026              |\n"
     "|  ... 40 more rows ...               |\n"
     "+--------------------------------------+\n"
     "\n"
     "Human table. Agent must parse box-drawing\n"
     "chars, gets 40 fields it didn't need.",
     "See: ", "Reinhard, J. (2026). CLI Tools vs MCP: Better AI Agents With Less Context.",
     "https://jannikreinhard.com/2026/02/22/why-cli-tools-are-beating-mcp-for-ai-agents/",
    ),

    ("05", "Use-effectively",
     "H9", "Scoped intent",
     "Authorization is granular and intelligible up front. The agent knows what it's allowed to do before it tries.",
     "$ hs contacts create --email j@co.com\n"
     "Error (exit 3): INSUFFICIENT_SCOPE\n"
     "  Required: crm.objects.contacts.write\n"
     "  Current:  crm.objects.contacts.read\n"
     "  Fix: hs auth add-scope\n"
     "       crm.objects.contacts.write\n"
     "\n"
     "Agent reads error, knows exactly\n"
     "what scope to request.",
     "$ hs contacts create --email j@co.com\n"
     "Error: Permission denied. (exit code 1)\n"
     "\n"
     "Which permission? Agent tries three\n"
     "different scope requests or gives up.",
     "See: ", "Willison, S. The Lethal Trifecta for AI Agents.",
     "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/",
    ),

    ("05", "Use-effectively",
     "H10", "Observability and audit",
     "Every agent action is traceable, attributable, and visible to the customer in real time.",
     '{ "id": "123",\n'
     '  "updatedBy": "agent:card-sort-bot",\n'
     '  "correlationId": "abc-123",\n'
     '  "updatedAt": "2026-05-20T12:00:00Z" }\n'
     "\n"
     "Every mutation attributed to the specific\n"
     "agent. Admin sees what happened and who.",
     '{ "id": "123",\n'
     '  "updatedAt": "2026-05-20T12:00:00Z" }\n'
     "\n"
     "Was this an agent? A user? A workflow?\n"
     "A bulk import? No trail.\n"
     "One agent mistake propagates unseen.",
     "See: ", "Nielsen, J. (1994). 10 Usability Heuristics for User Interface Design — #1: Visibility of System Status.",
     "https://www.nngroup.com/articles/ten-usability-heuristics/",
    ),
]


# ──────────────────────────────────────────────────
# Build the presentation
# ──────────────────────────────────────────────────

prs = Presentation()
prs.slide_width = SLIDE_WIDTH
prs.slide_height = SLIDE_HEIGHT
blank_layout = prs.slide_layouts[6]

for entry in heuristics:
    (sec_num, cluster, h_num, h_name, h_rule,
     do_text, dont_text, cite_prefix, cite_text, cite_url) = entry
    make_heuristic_slide(prs, blank_layout, sec_num, cluster,
                         h_num, h_name, h_rule, do_text, dont_text,
                         cite_prefix, cite_text, cite_url)

output_path = "/Users/mhazlewood/home-base/personal-projects/agentic-usability/docs/heuristic-slides-v3.pptx"
prs.save(output_path)
print(f"Saved: {output_path}")
print(f"Slides: {len(prs.slides)}")
