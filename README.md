---
name: agentic-usability
description: Working area for agent usability (heuristics, criteria, and frameworks for evaluating whether APIs and CLIs, the primary agent-facing surfaces, and MCP tools, the governed transport layer, are usable by AI agents). Cite this when reviewing API/CLI/MCP designs, framing the agent-as-consumer view alongside human consumers, or defining what "good" means for agent-facing surfaces.
type: project-doc
title: "Agentic Usability README"
project: agentic-usability
created: 2026-05-04
updated: 2026-08-26
tags: [agentic-usability, heuristics, api, cli, mcp, developer-platform]
---

# Agentic Usability

_Project home: [[personal-projects/agentic-usability/status|Agentic Usability status]]. Related: [[personal-projects/agentic-usability/heuristics-v0|Heuristics v0]], [[personal-projects/agentic-usability/knowledge/prior-art|Prior Art]], [[personal-projects/agentic-usability/knowledge/frameworks-crosswalk|Frameworks Crosswalk]], [[personal-projects/agentic-usability/knowledge/concepts-glossary|Concepts Glossary]]. Strategic trigger: [[knowledge/strategy-docs/cpto-vision-2026-05|CPTO Vision 2026-05]]. Human-side analog: [[knowledge/design-quality/dx-quality-rubric|DX Quality Rubric]]._

**[Read the framework overview](https://markhazlewood42.github.io/agentic-usability/)**, covering all 10 heuristics, core concepts, references, and current status.

**Core research question this work aims to answer:**

> What are the qualities of an API or CLI interface that make it easier or harder for an agent to reason about and use effectively?

Nielsen wrote his 10 usability heuristics in 1994 for human users of GUIs. There is no equivalent canon for agents as consumers of APIs, CLIs, and tool surfaces. This is a working area for building one, starting with HubSpot's developer platform context, generalizable beyond it.

## Why this exists

Two things changed at once in 2025–2026:

1. Agents became a real consumer of API and tool surfaces, not a hypothetical one (MCP, ChatGPT/Claude/Gemini connectors, multi-step tool use).
2. HubSpot publicly committed to "anything you can do inside HubSpot, you should be able to do through an API" (CPTO blog post, 2026-05-04). See `knowledge/strategy-docs/cpto-vision-2026-05.md`.

APIs and CLIs have always had both human and programmatic consumers (scripts, automations, CI pipelines). Agents are a new kind of programmatic consumer with distinct design requirements: stateless per-session, non-deterministic reasoning, token-bounded context, and no ability to fall back on tutorials or teammates when the surface is ambiguous.

Some of what makes a surface usable for humans helps agents (consistent naming, good errors, clear scopes). Some doesn't (visual hierarchy, terse human-readable copy). Some things help agents specifically and barely register for other consumers (typed errors over prose, lean response shapes, self-describing schemas).

Within the agent-as-consumer frame, not all surfaces are equal. APIs and CLIs are the primary agent-facing surfaces. They're where agents do most of their work, and CLI in particular shows 4-35× token efficiency advantages over protocol-wrapped alternatives (Reinhard 2026, ScaleKit 2026, Firecrawl 2026). Every major AI lab shipped a terminal-native agent runtime in 2025-26 (Claude Code, Codex CLI, Gemini CLI, Goose, Amp), and LLMs know CLI conventions natively from training data. MCP serves a distinct role as a governed transport layer for multi-tenant production scenarios requiring per-user OAuth, audit trails, and compliance surfaces. The framework evaluates all three, but positions APIs and CLIs as the primary design targets. See `knowledge/concepts-glossary.md`: hybrid surface model.

This area is where we build the framework, then apply it to the work DPG ships.

## What's here (and what's coming)

| File | Purpose |
|---|---|
| `heuristics-v0.md` | First-cut list of 10 agent usability heuristics, working draft |

Planned:
- A scorecard or rubric, parallel to the DX quality rubric, for reviewing a surface against the heuristics
- A short paper / readout deck framing this for DPG and broader audiences (visibility play)
- Worked examples: applying the heuristics to a known HubSpot API or MCP tool

## Scope

**In scope:** API design and CLI design as primary surfaces; MCP tool design as a governed transport layer. Also: error semantics, schemas, naming/IA, scopes/permissions, audit/observability surfaces.

**Out of scope (for now):** prompt engineering, agent runtime design, model-side tool selection. The frame here is the *server side* of agent interaction: what the platform offers, not what the agent does with it.

## How to use this

When reviewing or designing an agent-facing surface:

1. Read `heuristics-v0.md`.
2. Apply each heuristic as a question. Where does the design fail it? Where is it ambiguous?
3. Note which heuristics are most load-bearing for the specific surface (CLIs lean on H1 `--help`, H2 flag consistency, H4 subcommand naming as IA, H6 pipe composability, H8 native token efficiency; APIs lean on H2, H4, H5, H6; MCP tools lean on H3, H5 structured errors, H9, H10).
4. Feed findings back into the heuristics. This is v0 and will evolve.

## Open questions to work through

- How do these compose with human DX heuristics? Is one rubric enough, or two?
- Where is the line between "agent usability" and "agent capability"? A capability gap (no API for X) is different from a usability gap (the API for X is hard to use).
- How do we test these empirically? Synthetic agent runs against a surface? Telemetry from real MCP traffic?
- Who's the audience for the heuristics: internal API designers? External developers? Both? Different framings.

## Related knowledge
- `knowledge/strategy-docs/cpto-vision-2026-05.md`, the strategic context that makes this work matter now
- `knowledge/personas/developer-journey-lexicon.md`, the human journey we're paralleling for agents
- `knowledge/design-quality/dx-quality-rubric.md`, the human-side analog this work parallels
- `real-projects/api-ia-study/`, the API IA work that depends on these heuristics
