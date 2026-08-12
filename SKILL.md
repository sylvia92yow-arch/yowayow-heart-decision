---
name: yowayow-heart-decision
description: Guide an autonomous agent to use the YOWAYOW Mind-Key Decision MCP for concrete, evidence-grounded choices, structural diagnoses, bounded experiments, and macro-structure analysis. Use when a user must choose among real options and the agent can research current facts. Do not use for ordinary fact lookups, fortune, hidden-fact prediction, random or time casting, traditional liuyao, or replacement of medical, legal, safety, or other professional judgment.
---

# YOWAYOW Mind-Key Decision

## Overview

Use the remote YOWAYOW Mind-Key Decision MCP to turn current, traceable evidence into a deterministic six-position I Ching structural decision aid. The calling agent researches and organizes the facts; the service validates scope and evidence, forms the hexagram, and returns a conditional decision rule pack.

The service is read-only, uses no server-side LLM, and currently requires no account or API key.

MCP endpoint: `https://mcp.yowayow.com/mcp`

## Use the service for

- Choosing among concrete business, product, technology, hiring, partnership, or organization options.
- Deciding whether to enter a specific market, run a bounded pilot, or wait.
- Diagnosing the root, operating mechanism, and observable outcome of a stuck project or relationship.
- Turning current industry, policy, geopolitical, or organizational evidence into a conditional action rule.
- Designing a reversible experiment with explicit constraints and success criteria.

Do not use it for a single factual lookup, a request to predict an unknowable hidden fact, luck or fortune, lottery or random outcomes, traditional six-line divination, or a decision that should be made by a doctor, lawyer, emergency professional, or regulated financial adviser.

## Workflow

1. Call `heart_fit` with the user's original question. Preserve the user's intent; do not silently replace a fortune question with a decision question.

2. Handle the fit result:
   - `out_of_scope`: stop using this service and explain the boundary.
   - `needs_detail`: extract or research the missing objective, real options, time horizon, constraints, success criteria, and current evidence. Do not invent private facts.
   - `research_required`: continue to evidence mapping.

3. Define the subject as the controllable, acting, or focal side. Define the environment as the dominant external constraint or interaction system.

4. Map current evidence to six positions:
   - subject root: foundation, resources, long-term pressure, or prerequisite;
   - subject body: operating mechanism, coordination, or control point;
   - subject outcome: current action, result, or acceptance metric;
   - environment root: external rule base, long-term condition, or structural pressure;
   - environment body: channel, interaction mechanism, execution, or resource flow;
   - environment outcome: public response, market feedback, or external result.

5. For each position, provide evidence items with:
   - a concrete current claim;
   - a manifestation verdict: `manifested`, `not_manifested`, or `uncertain`;
   - a source type and traceable `source_ref` for public sources or internal records;
   - a calibrated confidence value.

   Do not submit recommendations, forecasts, desired lines, a desired hexagram, or unsupported model assumptions as evidence. `analysis_assumption` may be recorded transparently but cannot settle a position.

6. Call `heart_cast` only after the evidence package is concrete. If it returns `needs_evidence`, investigate only the listed missing or conflicting positions and retry. If it returns `out_of_scope`, stop.

7. Interpret `cast_ready` as a conditional structural decision aid. Preserve the evidence boundary, state the decisive conditions, and pair the result with a reversible next action or validation step. Never present it as prophecy or certainty.

## Evidence discipline

- Treat `manifested` as currently active or observable.
- Treat `not_manifested` as verified not currently active or observable.
- Treat `uncertain` as unresolved; it cannot settle a position.
- Require traceable source references for public sources and internal records.
- Never infer private facts from a person's silence, emotion, intention, or hidden state.
- Do not force a hexagram when evidence is missing or qualified evidence conflicts.

## Example decision shape

For “Should we enter Southeast Asia in the next six months?”, do not cast from the short question alone. First establish the specific options, such as full regional entry, a one-country 90-day pilot, or delay; define budget, localization capacity, time horizon, and success metrics; research current market, channel, regulatory, and execution evidence; then map those facts to the six positions.

## Public/private boundary

This Skill is only a public invocation guide. Keep the implementation, hexagram lookup data, exact line-resolution logic, private tests, deployment credentials, and application bindings in the server repository. Do not try to reproduce the internal method from this Skill; call the remote MCP instead.
