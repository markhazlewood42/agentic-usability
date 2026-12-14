---
type: project-doc
title: "DevRel Community Signals 2026-04"
project: agentic-usability
created: 2026-04-30
updated: 2026-08-26
tags: [agentic-usability, devrel, community-signals, mcp, cli, research]
---

# DevRel Community Signals — Agentic Builder Pull (April 2026)

_Project: [[personal-projects/agentic-usability/status|Agentic Usability status]]. Surfaced via [[personal-projects/agentic-usability/knowledge/eco-allhands-2026-05-07|Eco All-Hands 2026-05-07]] (SJ Morris). Earmarked for Phase 3 worked examples against the [[personal-projects/agentic-usability/heuristics-v0|Heuristics v0]]._

Source: SJ Morris (DevRel), Common Room data pull for Roger Brown. Two rounds: 72-hour window (12 contacts) and 30-day US-only (50 contacts). Keywords covered ~40 terms across tooling, personas, and friction themes. Original data in `docs/devrel-community-readout/`.

## Methodology notes

- Searched Common Room activities across LinkedIn, HubSpot Khoros, HubSpot Developers Slack, Community Advocates Slack, Guided Onboarding Slack, Twitter, GitHub, StackOverflow
- Scoring weighted friction mentions highest (5x), technical tooling (3x), persona (2x), discussion participation (2x)
- Friction-signal keyword hits came back at **zero** in both rounds, despite clear friction signals in the actual activity text. The keyword set searched for "MCP rate limits", "API rate limits", "scoped API" but real users say "I'm stuck," "returning this error," "completely stuck." This vocabulary mismatch is itself relevant to H1 and H9: names should match mental models, not internal architecture.

## Signals relevant to the agentic usability framework

### MCP vs CLI efficiency (validates CLI elevation)

**Shawn Tenam** — GTM Advisor, MeetVisitors (appears in both rounds, scored 19/32)

> "HubSpot MCP just went GA. My 65-day Claude Code log already answered whether to switch. 5.94B cache reads, 92.6% hit rate, zero MCP sessions. Same deal, 3x cheaper without it. Each MCP call is its own session. No shared context."

Independent field data from a 65-day production log. Quantitative confirmation of the CLI > MCP finding elevated in May 2026. The "each MCP call is its own session, no shared context" observation maps directly to H7 (Token economy) and the context-economy concept in the glossary. His other post describes using Claude Code + Private Apps + terminal as the preferred HubSpot admin surface, bypassing MCP entirely.

**Relevant heuristics:** H7 (Token economy), context-economy concept

---

### MCP tool surface instability

**Sten-Martin Andreassen** — HubSpot Specialist, Borregaard (scored 20)

> "Is this tool no longer available? search_owners... Returning this error: Owner listing not available via HubSpot MCP. Use ge[t]..."

Agent (or human acting through agent tooling) tried a tool that existed in its training data or schema but was removed or renamed. The tool surface changed underneath the agent's model of it. No graceful deprecation signal, just a runtime error pointing to a different tool.

**Relevant heuristics:** H1 (Discoverability), H3 (Self-describing surface), H11 candidate (Versioning and breaking changes)

---

### Scope naming doesn't map to capability

**Logan Armstrong** — Founder/CEO, Empty Cup Digital (scored 18)

> "We're unable to create Notes from a Custom Code Action workflow regardless of which API path we use. Both return 403 errors. There is no Notes-specific scope in Private App settings — the docs indicate Contacts write should cover it."

The scope name ("Contacts write") implies a capability boundary that doesn't match the actual permission model. An agent following the schema and docs would request the scope it's told covers Notes, get a 403, and have no structured signal about what scope it actually needs (because the scope doesn't exist in the UI).

**Relevant heuristics:** H4 (Machine-actionable errors), H9 (Naming as IA), H1 (Discoverability)

---

### Undocumented scope names

**Rolando Carias** — Lead Software Engineer, Trovatrip (scored 17)

> "Does anybody know what the 'automation' and 'oauth' scopes are and where to set them in HubSpot settings (this is for private apps)"

Scopes exist in the API's requirements but don't appear in the Private App settings UI, and aren't documented. An agent would encounter these as required scopes in an error response, attempt to provision them, and fail silently or loop.

**Relevant heuristics:** H1 (Discoverability), H3 (Self-describing surface)

---

### Auth type naming mismatch

**Brennan Nowers** — Full Stack Developer, HarvestROI (scored 14)

> "I created a dev Project private app with static auth and deployed it. Why does it say Auth Type: Static, yet I am not provided an API key, only a client ID and secret?"

"Static auth" implies a fixed credential (API key). The system actually provides OAuth-style client credentials. The name creates a false mental model. Agents consuming this surface would make the same wrong inference about what credential type to use.

**Relevant heuristics:** H9 (Naming as IA), H2 (Predictable shapes)

---

### Webhook schema inconsistency

**Chris Mallonee** — Sr Solution Architect, INDIGO TRIGGER (scored 12)

> "Call engagement webhooks deliver with incorrect objectTypeId"

The objectTypeId in webhook payloads doesn't match the expected value for the object type. An agent processing webhooks would route on objectTypeId and silently misclassify events.

**Relevant heuristics:** H2 (Predictable shapes), H4 (Machine-actionable errors)

---

## Broader patterns (not direct usability bugs but contextually useful)

### Vibe coding as agent usability success case

**Brandon Dith-Berry** — Dir. Revenue Operations, Ampleo: *"I vibe coded a HubSpot deduplication tool in 10 minutes with Claude Code. The crazy part? It did it with 1 short prompt."* A non-developer accomplishing a real task through an agent intermediary. Works because the HubSpot API surface was agent-legible enough for Claude Code to navigate it from a natural language prompt. Gabby the Builder persona in action.

### Multi-MCP orchestration is the dominant real-world pattern

Tim Carden, DevCommX, Fivos Aresti all describe stacks of 6-8 MCP servers wired into Claude Code (HubSpot + Apollo + Instantly + Slack + etc.). The framework currently evaluates individual surfaces. Multi-tool composition introduces cross-surface usability questions (conflicting schemas, namespace collisions, competing conventions) not yet addressed in H1-H10.

### "Headless CRM" trend validates the framework's relevance

Kyle Poyar and Selim Maalouf both note Salesforce going "headless" (all of Salesforce + Slack exposed to agents). The industry is moving toward API-as-primary-surface for agents. The demand for an agent usability framework is growing, not shrinking.

## How to use this file

These examples are earmarked for Phase 3 (worked examples against HubSpot surfaces). Each maps to specific heuristics and includes the original quote for citation. The Tenam MCP/CLI data point is strong enough to cite in the annotated heuristics as independent quantitative evidence.
