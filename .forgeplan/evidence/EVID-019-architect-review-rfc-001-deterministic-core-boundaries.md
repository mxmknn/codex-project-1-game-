---
depth: tactical
id: EVID-019
kind: evidence
links:
- target: RFC-001
  relation: informs
status: draft
title: Architect review — RFC-001 deterministic core boundaries
---

# EVID-019: Architect Review — RFC-001 Deterministic Core Boundaries

## Structured Fields

evidence_type: audit
verdict: contradicts
congruence_level: 3
confidence: 0.98
parent_id: RFC-001

## Review Metadata

reviewer_identity: rfc-reviewer/architect-20260802-a
reviewer_role: architect-reviewer
generator_identity: forgeplan_creator/architecture
reviewed_artifact_id: RFC-001
reviewed_artifact_updated_at: 2026-08-01T22:40:17.741077+00:00
review_verdict: CONCERNS

## Measurement

Fresh independent Role B architecture review of canonical RFC-001 at the exact frozen revision above, read against active PRD-001 and related ADR-001. The reviewer did not generate or edit RFC-001, ADR-001, PRD-001, source, or tests.

Observed ground truth and checks:

- `forgeplan health` reported one draft RFC and one draft ADR; its duplicate-Evidence and phase-advisory findings do not determine this architecture verdict.
- `forgeplan get RFC-001 --json | jq '{id,updated_at,status,depth,title}'` returned `RFC-001`, `updated_at = 2026-08-01T22:40:17.741077+00:00`, `status = draft`, and `depth = standard`.
- `forgeplan validate RFC-001` returned `PASS -- 0 error(s), 0 warning(s)`; this establishes structural completeness only.
- Direct canonical reads covered all 499 RFC lines, all 170 ADR lines, and all 468 PRD lines.
- Frozen projection SHA-256 values were RFC `a02ab6f806d90017487de608a7aa08e1b867b27ba2c55a61c411826d773d5442`, ADR `a1d6cf35d2656900a8ad40f57699719b7838a766d0571e06b4c6632d3970c446`, and PRD `938dacd35e07adb0516e01aed233a8d6bebf580ef39a4b017f34a0478f9d3b03`.
- `git diff -- <RFC> <ADR> <PRD>` produced no output at review time.

## Result

The selected fixed-step integer core with imperative adapters is directionally correct and consistent with ADR-001, and the RFC maps most PRD gameplay, performance, security, IP, accessibility, and Prove obligations to modules and tests. It is not yet implementation-ready without architecture-level clarification. Three contract gaps leave material choices to the coder and can break the claimed SDL-free seam or deterministic lifecycle/event behavior. The required verdict is CONCERNS, not PASS; none of the findings asserts that the selected architecture must be abandoned.

## Findings

1. **HIGH — the public lifecycle API cannot implement its own specified restart contract as typed.** The RFC exposes `new_game(config: GameConfig) -> GameState` and `transition_app(state: GameState, commands: Sequence[TickCommand]) -> GameState`, while its state machine requires restart to increment `session_index`, derive `(base_seed + session_index) mod 2^64`, clear deadlines/input/entities/counters, and initialize configuration-derived timers. The listed `GameState` has no `GameConfig` or base seed, and `transition_app` receives no config and returns no events/snapshot. Meanwhile `simulation.py` is described as owning both the state machine and the ten-phase `step`, but the STEP pseudocode does not call `transition_app` or define START/GAME_OVER command handling. A coder must therefore choose among embedding config in state, changing the signature, moving reset into `step`, or having `app.py` orchestrate lifecycle—choices with different purity, dependency, event-order, and replay consequences. Close this by defining one authoritative lifecycle transition API, its configuration/session inputs, tick increment/reset semantics, command validation by app state, and its event/snapshot output.

2. **HIGH — the exact 14-module boundary does not actually guarantee the claimed SDL-free headless path.** `input.py` owns both Pygame timestamp capture and trace parsing, and the permitted graph explicitly routes `headless -> input`. Yet the same RFC and ADR require headless execution without SDL display initialization and isolate Pygame outside the core/proof seam. The contract does not forbid module-scope `pygame` import or state exactly how the trace half can be imported when Pygame is missing/uninitialized. The exact module count also prevents the obvious separation into `input_pygame.py` and `input_trace.py` unless another boundary changes. Specify a dependency-safe isolation mechanism and test—for example, a standard-library-only trace module/protocol and a Pygame-only live adapter—then revise the exact module count and C4/component mapping if necessary.

3. **HIGH — canonical inputs and outputs are digest-bound before their semantic schemas are complete.** `TickCommand` defines only tick, ordinal, and kind; the RFC does not fix the trace file grammar/encoding, duplicate tick/ordinal policy, out-of-order handling, legal command transitions, unknown fields, or whether rejected records consume ordinals. `GameEvent` likewise gives an envelope but no complete event-name/payload/snapshot schema, while `schemas/events-v1.json` is scheduled to be authored during Build. `config/default.json` is described by categories rather than an exact key/type/range/cross-field schema. Because canonical bytes, command order, and event payloads drive FR-010/NFR-003 replay, these are architecture contracts rather than incidental coding details. Freeze the three schemas or provide exhaustive typed contracts and validation rules before build unlock; add the trace identifier/digest to run provenance and specify how candidate identity is attached to, but kept separate from, byte-identical gameplay output.

4. **MEDIUM — immutable publication is asserted but not made type-enforceable.** `GameState.entities_by_seq`, `spawn_deadlines`, `denial_counters`, event payloads, and `release_state: ...` are intentionally abbreviated, despite the claim that all carriers are frozen and mutable collections are never exposed. A frozen dataclass containing dict/list values remains externally mutable. Define concrete immutable collection/value types, the phase-local builder-to-frozen-state conversion, aliasing rules, and the complete entity/release tagged union. This is necessary for ADR-001's “pure boundary prevents feedback” hypothesis to be falsifiable rather than conventional.

5. **MEDIUM — the C4 Level 2 diagram presents in-process Python module groups as independently meaningful containers and omits important dependencies.** Application/CLI, input, core, and output are one local Python executable/deployable unit; the 14 entries are component/module boundaries. The L2 diagram also shows only `app -> assets`, although config/schema/direction validation is owned by `config.py`/`events.py` and both interactive and headless paths require those artifacts. Represent the executable and local artifact store at L2, move module groups to an L3 component view, and show trust-boundary validation and error/output flows. This would align the diagrams with the dependency text and avoid false deployment isolation.

6. **Resolved strengths and residual empirical risk.** The one-way core/adapters choice, integer Q16/Q1.30 model, explicit PCG state, single ten-phase orchestrator, atomic cap denial, bounded entity set, streaming output, sanitized error boundary, no-network/no-dynamic-code rules, original-expression controls, accessible UI criteria, rollback-by-candidate tuple, and phased headless-before-Pygame sequence are coherent with PRD-001 and ADR-001. Worst-case projectile candidate scans are bounded at MVP scale, and interactive FPS is correctly deferred to manifested Prove evidence. Residual risks—real OS timestamp fidelity, >=58 FPS, cross-baseline byte parity, learnability, silhouette recognition, licensing/provenance, and original-expression judgment—are explicitly routed to independent candidate-bound tests and do not themselves block architecture activation once the contract gaps above are repaired.

## Interpretation

This tactical draft Evidence informs RFC-001 only. It is an independent architecture review of the exact frozen revision. It is not a Guardian decision, target validation or activation, methodology score, phase transition, Build authorization, implementation, empirical candidate certification, or release approval.

## Congruence Level Justification

`congruence_level: 3` is warranted because the review directly inspected the exact canonical RFC revision, active parent PRD, related ADR, repository operating contract, reviewer role, complete module/dependency plan, C4 views, public interfaces, deterministic contracts, acceptance mapping, security/IP/accessibility controls, sequencing, and rollback semantics. The findings identify concrete architecture contract gaps and bounded remediation rather than speculative implementation preferences.

