---
depth: tactical
id: EVID-020
kind: evidence
links:
- target: RFC-001
  relation: informs
status: draft
title: Fresh architect review — RFC-001 closure and residual control semantics
---

# EVID-020: Fresh Architect Review — RFC-001 Closure and Residual Control Semantics

## Structured Fields

evidence_type: audit
verdict: contradicts
congruence_level: 3
confidence: 0.97
parent_id: RFC-001

## Review Metadata

reviewer_identity: rfc-reviewer/architect-20260802-b
reviewer_role: architect-reviewer
generator_identity: forgeplan_creator/rfc_resolver
reviewed_artifact_id: RFC-001
reviewed_artifact_updated_at: 2026-08-01T22:58:24.737169+00:00
reviewed_adr_id: ADR-001
reviewed_adr_updated_at: 2026-08-01T22:57:50.265237+00:00
review_verdict: CONCERNS

## Measurement

Fresh independent Role B architecture review of canonical RFC-001 at the exact frozen revision above, read against active PRD-001, the paired ADR-001 revision, and prior EVID-018/EVID-019. The reviewer did not generate or edit RFC-001, ADR-001, PRD-001, source, or tests.

Observed ground truth and checks:

- `forgeplan health` reported 23 artifacts, no active claims or build state, and only duplicate-Evidence/phase-advisory attention; those advisories do not determine this verdict.
- `forgeplan get RFC-001 --json | jq '{id,updated_at,status,depth,title}'` returned `updated_at = 2026-08-01T22:58:24.737169+00:00`, `status = draft`, and `depth = standard`.
- The same canonical query returned ADR-001 `updated_at = 2026-08-01T22:57:50.265237+00:00`, `status = draft`; PRD-001 `updated_at = 2026-08-01T22:32:40.828745+00:00`, `status = active`.
- Direct reads covered all 599 RFC lines, 276 ADR lines, 468 PRD lines, the Role B template, and EVID-018/EVID-019. Frozen projection SHA-256 values were RFC `12d3e5331649169264c62cb6c1f3c62acef4cf06f4131b34d77790a8d42105db`, ADR `98659c9df93c8aff7195603cf67ec8962bf2de7401416820caf9677b8afad485`, and PRD `938dacd35e07adb0516e01aed233a8d6bebf580ef39a4b017f34a0478f9d3b03`.
- The RFC hash differs from the prior frozen RFC hash `a02ab6f806d90017487de608a7aa08e1b867b27ba2c55a61c411826d773d5442` recorded in EVID-019, establishing a non-empty target revision. ADR likewise differs from EVID-019's prior `a1d6cf35d2656900a8ad40f57699719b7838a766d0571e06b4c6632d3970c446`.
- `git diff -- <RFC> <ADR> <PRD>` produced no output at review time, so the frozen projection files were stable relative to the repository index during review.

## Result

The revised RFC and ADR resolve every architecture category raised by EVID-018 and EVID-019 except two narrow canonical lifecycle/input seams. C4 Levels 1, 2, and 3 are now correctly separated; the lifecycle owner and public API are singular; canonical protocols and payload unions are exhaustive; public values are deeply immutable; headless and Pygame inputs are physically separated; the integer clock, package-resource, oracle-provenance, performance, cleanup, and single-error-owner policies are concrete. The remaining omissions still permit byte-different conforming implementations, so the architecture verdict is CONCERNS rather than PASS.

## Findings

1. **HIGH — START-before-seed has no canonical `rng_state`, so START→EXIT snapshot bytes remain undefined.** `GameState` and `CanonicalSnapshot` require an integer `rng_state`; `initial_state(config)` returns START and says the PCG is seeded for session 0 only when ENTER is accepted. The START call table also allows ESC_DOWN/CLOSE and requires an EXIT snapshot without accepting ENTER. The RFC fixes that snapshot's phase/tick and requires `rng_state` to be uint64, but never selects its value before the first seed expansion. A coder must choose a sentinel such as 0, the base seed, or a prematurely expanded state; each produces different canonical bytes and one choice would contradict the “only when ENTER is accepted” rule. Close this by defining the exact pre-session RNG value (or an explicit uninitialized tagged value and schema) and its START→EXIT snapshot bytes, with a normative golden vector. This same value must be aligned in ADR-001.

2. **HIGH — live lifecycle events are normalized but not mapped to the required `-1` control address.** The clock section assigns every polled event a tick using `ceil(effective_capture_units / 1,000,000,000)` and clamps late values to `state.tick`; it separately normalizes Enter, Esc, and QUIT. The lifecycle contract, however, accepts START/GAME_OVER actions only at `(target_session,-1)`. The RFC never states that `input_pygame.py` must bypass clock-derived addressing for lifecycle states, which target session it uses at the mapping point, or whether other same-poll held-key events are discarded before ordinal construction. Implementations can therefore emit tick 0, current retained GAME_OVER tick, or the required -1, and can differ on mixed-poll rejection versus adapter filtering. Close this with an explicit state-aware normalization rule: when the observed core state is START or GAME_OVER, map the first accepted lifecycle edge to the exact target-session `-1` slot, define treatment of all other events in that poll, and add START/restart/exit fake-clock and live-to-trace vectors. Preserve atomic rejection in `advance` as defense in depth.

3. **Resolved — prior lifecycle/schema/immutability/input/packaging/error concerns are substantively closed.** The single `initial_state`/`advance` seam includes a complete state call table, reset/tick/terminal ordering, atomic command validation, and phase ownership. `CanonicalSnapshot` is separated from `DiagnosticProjection`; event, snapshot, trace, config, candidate, manifest, and rejection contracts are enumerated. Concrete frozen tuple/tagged-union representations and recursive copy-freeze/alias rules close shallow immutability. `input_trace.py` and `headless.py` are standard-library-only, Pygame imports are limited/lazy, and subprocess proof is mandatory. `setuptools.build_meta`, exact pins, `importlib.resources`, editable/wheel parity, locks/licenses/manifests, output atomicity/backpressure, exit mapping, sanitized error ownership, and performance budgets are all chosen rather than deferred.

4. **Resolved — C4 L1/L2/L3 closure is complete and consistent with the paired ADR.** L1 shows player/tester, the offline system, and interactive-only OS/SDL. L2 now shows the one deployable CPython executable and the read-only local artifact store rather than treating module groups as containers. L3 exposes CLI/error ownership, validation, trace, simulation, immutable snapshot/event output, rendering/diagnostics, and typed error flows. The normative 15-module list and dependency rules reinforce the diagram, including the headless transitive-import boundary. No remaining C4 deployment or component-placement ambiguity was found.

5. **Residual empirical risk is correctly deferred, not hidden coder discretion.** M1–M3 performance, real OS/Pygame delivery fidelity, font fallback, accessibility, learnability, silhouette identification, balance, licensing/provenance, and original-expression judgment are explicitly assigned to candidate-bound independent Prove evidence. Phase 0 independently freezes schema/fixture/oracle bytes before coder Green. These items do not block the architecture once Findings 1–2 are made exact, but neither this review nor a later coder may convert them into pre-implementation pass claims.

## Interpretation

This tactical draft Evidence informs RFC-001 only. It verifies the exact RFC/ADR revisions and records two bounded architecture concerns. It is not a Guardian decision, methodology score, Evidence activation, RFC/ADR activation, target edit, phase transition, build unlock, source/test mutation, implementation authorization, or release approval.

## Congruence Level Justification

`congruence_level: 3` is warranted because the reviewer directly inspected the exact canonical RFC and ADR revisions, active PRD ground truth, prior independent findings, repository operating contract, reviewer role, all C4 levels, lifecycle/types/protocols/input boundaries, packaging/error/output/performance decisions, sequencing, and proof requirements. The two concerns arise from direct contradictions or omissions in byte-affecting public contracts, not from speculative implementation preferences.


