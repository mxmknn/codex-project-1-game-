---
depth: tactical
id: EVID-025
kind: evidence
last_modified_at: 2026-08-01T23:22:40.548123+00:00
last_modified_by: codex-mcp-client/0.146.0-alpha.9.2
links:
- target: RFC-001
  relation: informs
status: draft
title: Fresh architect review — RFC-001 final lifecycle and architecture gate
---

# EVID-025: Fresh Architect Review — RFC-001 Final Lifecycle and Architecture Gate

## Structured Fields

evidence_type: audit
verdict: contradicts
congruence_level: 3
confidence: 0.99
parent_id: RFC-001

## Review Metadata

reviewer_identity: rfc-reviewer/architect-20260802-c
reviewer_role: architect-reviewer
generator_identity: forgeplan_creator/rfc_lifecycle_resolver
reviewed_artifact_id: RFC-001
reviewed_artifact_updated_at: 2026-08-01T23:16:24.051576+00:00
reviewed_adr_id: ADR-001
reviewed_adr_updated_at: 2026-08-01T23:16:24.116178+00:00
parent_prd_id: PRD-001
parent_prd_status: active
parent_prd_updated_at: 2026-08-01T22:32:40.828745+00:00
review_verdict: CONCERNS

## Measurement

Fresh independent Role B architecture review of canonical draft RFC-001 and ADR-001 at the exact frozen revisions above, against active PRD-001 and the full concern lineage in EVID-018, EVID-019, EVID-020, and EVID-022. The reviewer did not generate either target revision and did not edit RFC-001, ADR-001, PRD-001, any prior Evidence, source, tests, score, activation, target status, links other than this Evidence's creation-time `informs` parent relation, or phase state.

Observed ground truth and checks:

- `forgeplan health` reported 26 artifacts before this Evidence, with duplicate-Evidence and advisory phase findings unrelated to the frozen architecture verdict.
- Canonical `forgeplan_get` reads immediately before Evidence creation returned RFC-001 `draft/standard` at `2026-08-01T23:16:24.051576+00:00`, ADR-001 `draft/standard` at `2026-08-01T23:16:24.116178+00:00`, and PRD-001 `active/standard` at `2026-08-01T22:32:40.828745+00:00`.
- Direct reads covered the full RFC and ADR, active PRD difficulty/tick and acceptance clauses, the Role B reviewer template, and every finding in EVID-018/EVID-019/EVID-020/EVID-022.
- Projection SHA-256 values observed at review time were RFC `88978b514cfcd9c28faae7b9ce8c325623f87d7d38b8b58d5c889615aa1a4dfb`, ADR `be35b403e4cc70381000176f7003e748ed1817f7c375d48b7c20f6c6fe85353a`, and PRD `938dacd35e07adb0516e01aed233a8d6bebf580ef39a4b017f34a0478f9d3b03`.
- `git diff -- <RFC> <ADR> <PRD>` produced no output at review time.
- No target validation, methodology scoring, activation, build unlock, source execution, or test execution was performed.

## Result

The revised RFC and ADR close the prior architecture, C4, lifecycle-control, live-input, headless completion, CLI/output, deep-immutability, packaging/resource, clock, oracle-provenance, performance, cleanup, and single-error-owner concerns. One localized but canonical cross-contract inconsistency remains in snapshot difficulty at level boundaries. The selected fixed-step/core-adapter architecture does not need replacement, but the frozen revision still permits or requires an event stream that contradicts the active PRD's exact difficulty-change instant. The review verdict is CONCERNS.

## Findings

1. **HIGH — canonical snapshot difficulty advances one record group before the normative difficulty transition.** RFC-001 says `GameState.tick` is the next PLAYING tick, so after processing tick `t` the returned state and `CanonicalSnapshot.tick` are `t+1`, while the phase-10 snapshot envelope remains stamped `t`. It then defines snapshot `difficulty` as `min(5,tick//7200)` from that returned-state tick. Consequently, after processing tick 7199, the phase-10 envelope is tick 7199 but its payload is `tick=7200,difficulty=1`. Active PRD-001 instead defines level L as `min(5,floor(tick_index/7200))` and says it changes exactly at tick index 7200. RFC-001 also places `difficulty_changed` in phase 2, so that event occurs only when processing tick 7200. The canonical stream therefore reports L1 in the preceding tick-7199 snapshot before its own phase-2 change event; a terminal selected at tick 7199 would freeze the same premature L1 even though tick 7200 never executes. ADR-001 inherits the exact RFC snapshot contract and does not resolve the mismatch. Close this by choosing one authoritative notion of snapshot difficulty consistent with PRD tick-index semantics—such as storing committed difficulty in GameState or deriving the phase-10 value from the processed envelope tick—and then reconciling `snapshot_of` equality and the returned-state tick contract. Independently frozen boundary vectors must cover nonterminal and terminal ticks 7199/7200 and all later level boundaries.

2. **RESOLVED — lifecycle and control-slot lineage from EVID-020/EVID-022 is closed.** `PRESESSION_RNG_STATE=0` and every initial field are exact; START, PLAYING, and GAME_OVER exit preserve explicit model/session/tick values; phase-0 envelope ticks versus snapshot ticks are fully distinguished; state-aware Pygame normalization bypasses clock addressing in START/GAME_OVER; mixed polls, repeats, held events, multiple exits, buffered replacement, and target-session `-1` vectors are normative.

3. **RESOLVED — headless trace completion and public CLI/output behavior are closed.** `session_count` counts ENTER-created sessions only; START exit, PLAYING exit, GAME_OVER exit, natural-GAME_OVER EOF, PLAYING EOF fill, total PLAYING-call budget, unreachable groups, and no-implicit-EXIT outcomes are exact. The long-option grammar, mode/default rules, resource overrides, sink ownership, path alias checks, overwrite/no-clobber behavior, stdout/stderr behavior, BrokenPipe branches, atomic file ordering, and exit precedence are specified and mirrored in ADR-001.

4. **RESOLVED — architecture, C4, dependency, schema, and immutability boundaries are coherent apart from Finding 1.** C4 L2 represents one deployable executable plus a validated read-only artifact store; L3 assigns CLI/error, headless, Pygame input, core, schema/output, render, and diagnostic flows. Exactly 15 modules are assigned. The standard-library-only headless transitive graph and Pygame-absent subprocess proof are explicit. Config, direction, trace, event, snapshot, candidate, fixture, manifest, and licensing contracts are byte-oriented and pre-Green oracle creation remains independent. Public carriers and nested payloads are recursively immutable with copy-freeze and retained-alias tests.

5. **RESOLVED — packaging, error, cleanup, and empirical-boundary concerns are closed at the architecture-contract level.** The build backend/pins, hash lock, `importlib.resources` lookup, editable/wheel parity, asset/license manifests, single CLI error owner, sanitized stderr, bounded output/backpressure, fault/cleanup behavior, performance fixtures, and rollback triggers are selected decisions. M1-M3 timing/performance, accessibility, learnability, silhouette, balance, licensing/provenance, and original-expression outcomes correctly remain candidate-bound independent Prove obligations rather than pre-Build PASS claims.

## Interpretation

This tactical draft Evidence informs RFC-001 only. It records a fresh independent architecture gate over the exact frozen RFC/ADR revisions. The CONCERNS verdict is caused solely by the boundary-tick snapshot difficulty inconsistency; it does not reopen the repaired lifecycle, headless, CLI, C4, immutability, packaging, output, or error-control designs and does not reject the selected architecture.

This Evidence is not a Guardian decision, methodology score, Evidence activation, RFC/ADR activation, phase transition, build unlock, implementation authorization, target edit, source/test edit, empirical candidate certification, or release approval. Any RFC or ADR revision makes this conclusion stale and requires a fresh review.

## Congruence Level Justification

`congruence_level: 3` is warranted because the review directly inspected the exact canonical RFC and ADR revisions, active PRD revision, all prior concern Evidence, lifecycle and trace state machines, public canonical schemas, C4/module boundaries, headless/Pygame dependencies, CLI/resource/output rules, deep immutability, packaging, error ownership, pre-Green oracle sequencing, performance contracts, and completion criteria. The remaining concern is demonstrated by substituting the exact boundary tick 7199 into the RFC's own returned-state and snapshot formula and comparing the result with the active PRD's exact tick-index rule.



