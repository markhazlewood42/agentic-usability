---
name: agentic-usability-heuristics-v0
description: First-cut 10 heuristics for evaluating agent usability of APIs, CLIs, and MCP tool surfaces. Working draft to iterate on. Use when reviewing a developer platform surface for agent-readiness or framing what agent usability means.
type: project-doc
title: "Agent Usability Heuristics v0"
project: agentic-usability
created: 2026-05-04
updated: 2026-08-26
tags: [agentic-usability, heuristics, api, cli, mcp]
---

# Agent Usability Heuristics — v0

_Project: [[personal-projects/agentic-usability/status|Agentic Usability status]]. Annotated companion: [[personal-projects/agentic-usability/heuristics-v0-annotated|Heuristics v0 Annotated]]. Vocabulary: [[personal-projects/agentic-usability/knowledge/concepts-glossary|Concepts Glossary]]._

**Status:** Working draft, 2026-05-04. Iterate freely. Heuristic numbers are sticky (don't renumber), but wording and ordering of body text can change.

These are intended as a parallel to Nielsen's 10 for human GUI usability, applied to surfaces an AI agent reads, calls, and interprets. Each heuristic includes a one-line rule, why it matters for agents specifically, a "fails this when" example, and where it lands hardest in HubSpot's surfaces.

---

## H1. Discoverability without trial and error

**Rule:** The agent can find the right capability from a description of intent, not by trying things until something works.

**Why for agents:** Humans skim and recover from wrong choices visually. Agents recover by retrying, which is expensive in tokens and dangerous in side effects. The cost of "wrong call, then try the next one" is much higher for agents than for humans.

**Fails this when:** Two endpoints with overlapping responsibilities, no clear signal which is canonical. Names don't match the agent's natural framing of intent. No "search for capability" affordance in the surface. CLI has no `--help` at the subcommand level. No `list` or `search` subcommand for browsing available operations.

**HubSpot hot spots:** REST IA (multiple ways to fetch contacts), MCP tool catalog (which tool for which intent), CLI subcommand discoverability via `hs <service> --help`.

---

## H2. Predictable shapes

**Rule:** Inputs and outputs are typed, deterministic, and consistent. The same concept has the same shape across the surface.

**Why for agents:** Agents pattern-match on shapes more than humans do. A `contact` that looks one way in one endpoint and another way three calls later is a hallucination magnet.

**Fails this when:** Pagination differs between resources. Date formats vary. ID fields named inconsistently (`id` vs `objectId` vs `vid`). Required fields turn optional in some contexts without clear schema signal. CLI output format changes based on context (table for humans, JSON for scripts) without a consistent `--output json` flag. Same flag name means different things across subcommands.

**HubSpot hot spots:** v1/v2/v3 API drift, CRM object normalization across endpoints, CLI output format consistency across `hs` subcommands.

---

## H3. Self-describing surface

**Rule:** Every endpoint, tool, or command returns enough metadata to be understood without out-of-band documentation.

**Why for agents:** Agents have no prior context unless it was injected into the prompt. A self-describing surface lowers the cost of cold-start use. Schemas, examples, annotations, and inline help matter.

**Fails this when:** OpenAPI spec exists but isn't loaded/loadable by the agent. MCP tool descriptions are one-liners. Error responses don't say which field caused the problem. CLI `--help` text is a one-liner with no parameter descriptions, no usage examples, no return format description.

**HubSpot hot spots:** MCP tool descriptions, OpenAPI quality, CLI `--help` quality across `hs` commands. Help text is the CLI equivalent of an OpenAPI spec for agents (see concepts-glossary.md: help-text-as-schema).

---

## H4. Naming as IA

**Rule:** Names carry meaning. Similar things are named similarly. The lexicon agents see in tool/endpoint names matches the lexicon humans see in docs.

**Why for agents:** Agents lean on names harder than humans do because they often pick a tool from a name alone. Naming is the first and most-used affordance. A bad name is a wrong call.

**Fails this when:** Verbs and nouns drift across the surface. The same concept has three names. Internal jargon leaks into public names. Categorization in the IA doesn't match how agents would group capabilities by intent. CLI subcommand hierarchy doesn't match the mental model (`hs contacts` vs `hs crm contacts` vs `hs objects contacts`). Verb placement is inconsistent (`hs create contact` vs `hs contact create`).

**HubSpot hot spots:** This is exactly the API IA Study's territory. See `real-projects/api-ia-study/`. For CLI: subcommand tree structure as IA. git's subcommand model is the reference implementation (see frameworks-crosswalk.md).

---

## H5. Errors that are machine-actionable

**Rule:** Errors are typed, coded, and include structured recovery information. Prose alone fails.

**Why for agents:** Humans read "Sorry, that didn't work, try again later" and infer intent. Agents read it literally and either retry blindly or hallucinate a fix. Agents need an error shape they can branch on.

**Fails this when:** All errors are 500s with a string body. Codes are inconsistent across services. No structured "what to do next" hints. Validation errors don't identify the offending field. CLI exits with code 1 for all errors (no distinction between auth failure, validation error, and server error). Error messages go to stdout mixed with data instead of stderr. MCP's structured JSON-RPC error format is genuinely better than CLI's ad-hoc exit codes + stderr. This is the one usability dimension where MCP has an edge.

**HubSpot hot spots:** Error normalization across CRM v3, public API legacy endpoints, CLI error output and exit code consistency across `hs` commands.

---

## H6. Composability

**Rule:** Outputs of one operation match inputs of related operations without translation.

**Why for agents:** Multi-step agent workflows chain calls. Every translation step (IDs, formats, references) is a place to fail. A composable surface lets the agent move data between calls without reshaping.

**Fails this when:** "List" returns IDs in one shape, "Get" wants a different shape. Pagination tokens aren't reusable. Reference fields aren't directly callable. CLI output isn't pipeable (human-formatted tables instead of structured text). No way to pass one command's output as another command's input without manual parsing. `--output json` is inconsistent or absent.

**HubSpot hot spots:** Cross-object associations, bulk vs single operations, search returning shapes that differ from get-by-id, Unix pipe composability across `hs` CLI subcommands.

---

## H7. Idempotency and safe retry

**Rule:** Operations declare their idempotency. Agents can retry on failure without guessing at side effects.

**Why for agents:** Agents retry constantly. If the platform doesn't tell the agent which operations are safe to retry, the agent will either over-retry (duplicates) or under-retry (give up too easily). Both are bad.

**Fails this when:** No idempotency keys on writes. POST that's actually upsert, not documented as such. DELETE that isn't idempotent (returns 404 on second call). CLI write operations don't support `--dry-run` for safe preview.

**HubSpot hot spots:** Webhook delivery, batch object writes, deploy operations, `--dry-run` support across `hs` write commands.

---

## H8. Token economy

**Rule:** Responses are lean by default and expandable on request. No mandatory bloat.

**Why for agents:** Every byte of response goes into a context window the agent has to pay for. A 50-field object when the agent needed two fields is taxation by API design.

**Fails this when:** No field selection (`?fields=name,email`). Default response includes deeply nested associations. Pagination defaults to absurdly large pages. CLI returns verbose human-friendly output by default with no `--quiet` or `--output json` flag for lean machine consumption.

**HubSpot hot spots:** CRM object reads (default association expansion), search results, "everything I might want" payloads. Note: token economy is CLI's *native advantage* over API and MCP. Text output is inherently leaner than JSON-RPC envelopes. Empirically, CLI is 4-35× more token-efficient than MCP for equivalent operations (Reinhard 2026, ScaleKit 2026).

---

## H9. Scoped intent

**Rule:** Authorization is granular and intelligible up front. The agent knows what it's allowed to do before it tries.

**Why for agents:** A 403 mid-flow is a debugging nightmare for an agent. Agents need to know the boundaries of their authority at the start, in machine-readable form, and react to scope changes cleanly.

**Fails this when:** Scopes aren't visible to the agent. Granted scopes can't be queried. Scope names don't match capability names. Failure mode is generic 403 with no hint about which scope is missing. CLI doesn't report current auth context or available scopes on invocation.

**HubSpot hot spots:** OAuth scope granularity, scope-to-endpoint mapping, agent runtime scope visibility, `hs auth` context reporting.

---

## H10. Observability and audit

**Rule:** Every action an agent takes is traceable, attributable, and visible to the customer in real time.

**Why for agents:** Agents operate at scale. One mistake propagates fast. Customers (and admins) need to see what an agent did, when, and on whose authority, both for trust and for recovery. This is the design surface behind "trusted by default."

**Fails this when:** Agent actions aren't distinguishable from user actions in audit logs. No per-agent attribution. Customer-facing visibility into agent activity is absent or generic. CLI operations don't log an audit trail distinguishable from direct user actions.

**HubSpot hot spots:** Activity feeds for portal admins, agent attribution in audit logs, governance UX for "what is this agent doing in my portal." CLI audit trail attribution.

---

## How H1–H10 cluster

The project's core research question splits cleanly into two halves: "easier or harder to **reason about**" and "easier or harder to **use effectively**." That gives us the primary organizing cut for the heuristics.

### Primary cut: reason-about vs use-effectively

**Reason-about heuristics** (predict the surface before calling it):

- H1 Discoverability: can the agent locate the right capability?
- H2 Predictable shapes: does the surface behave consistently enough to anticipate?
- H3 Self-describing: does the surface tell the agent what it does and what it needs?
- H4 Naming as IA: do names carry enough meaning to pick from?

**Use-effectively heuristics** (act on the surface and recover well):

- H5 Errors: when something fails, can the agent branch and try the right thing?
- H6 Composability: can outputs flow into downstream calls without translation?
- H7 Idempotency: can the agent retry safely?
- H8 Token economy: can the agent operate without bloat eating its context?
- H9 Scoped intent: can the agent stay inside its authority by design?
- H10 Observability: when the agent acts, is the action legible to humans after the fact?

CLI surfaces tend to have native advantages on the reason-about half (help text as schema, subcommand trees as IA, predictable flag conventions from training data) and on token economy (text output is inherently leaner than protocol envelopes). MCP's advantage is concentrated on governance-related heuristics (H9, H10) and on H5's structured error format.

This split matters because failures cluster differently across the two halves. Reason-about failures show up as the agent picking the wrong call or hallucinating shape. Use-effectively failures show up as runtime errors, retry storms, scope mismatches, and trust gaps. Different evaluation methods will likely apply to each half.

### Secondary cut: by quality dimension

Same heuristics, different lens. Useful when triaging which heuristics matter most for a specific surface:

- **Predictability** (H1, H2, H4): can the agent get to the right call cleanly?
- **Legibility** (H3, H5, H8): can the agent read what comes back without bloat or guessing?
- **Safety** (H7, H9, H10): can the agent operate without blowing things up, and can humans see what it did?
- **Composability** (H6): can multi-step work chain cleanly?

Both clusterings may evolve. They're sense-making aids, not category systems.

## What's not in here yet

- Latency/throughput. Does perf belong as a usability heuristic for agents? Probably yes for some surfaces (interactive agents); maybe no for batch.
- Stateful interactions. Sessions, long-running tool calls, async work. Most heuristics here assume request/response.
- Versioning. Overlaps with predictability and idempotency, but probably deserves its own heuristic given how much agent breakage will come from version drift.
- Documentation as a surface. Docs are a thing agents read too. Worth a heuristic on docs-for-agents specifically.

## Sources and influences (to be expanded)

- Nielsen's 10 usability heuristics (1994), the obvious parallel
- Cooper / Goodwin on goal-directed design, applied to agent goals
- HubSpot API standards working group output (Rachel Kellam et al.)
- MCP design notes from Anthropic
- Internal HubSpot CHIRP design conventions
- Field experience with Claude Code and agent tool use, 2025–2026
