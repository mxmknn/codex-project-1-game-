---
depth: tactical
id: EVID-022
kind: evidence
links:
- target: RFC-001
  relation: informs
status: draft
title: Fresh system-dev review — RFC-001 revised implementation executability
---

# EVID-022: Fresh System-Dev Review — RFC-001 Revised Implementation Executability

## Structured Fields

evidence_type: audit
verdict: contradicts
congruence_level: 3
confidence: 0.98
parent_id: RFC-001

## Review Metadata

reviewer_identity: rfc-reviewer/system-dev-20260802-b
reviewer_role: system-dev
generator_identity: forgeplan_creator/rfc_resolver
reviewed_artifact_id: RFC-001
reviewed_artifact_updated_at: 2026-08-01T22:58:24.737169+00:00
reviewed_adr_id: ADR-001
reviewed_adr_updated_at: 2026-08-01T22:57:50.265237+00:00
review_verdict: BLOCKER

## Measurement

Fresh independent Role B system-development review of the exact frozen RFC-001 and ADR-001 revisions above, against active PRD-001 at `2026-08-01T22:32:40.828745+00:00` and the prior EVID-018/EVID-019 findings. The reviewer did not generate the target revisions and did not edit the RFC, ADR, PRD, source, tests, score, activation, target status, or phase.

Observed ground truth and checks:

- `forgeplan health` reported 23 artifacts and a draft Standard RFC/ADR; unrelated duplicate-Evidence and advisory phase findings do not determine this verdict.
- `forgeplan get RFC-001 --json | jq '{id,updated_at,status,depth}'` returned `RFC-001`, `2026-08-01T22:58:24.737169+00:00`, `draft`, `standard`.
- `forgeplan get ADR-001 --json | jq '{id,updated_at,status,depth}'` returned `ADR-001`, `2026-08-01T22:57:50.265237+00:00`, `draft`, `standard`.
- `forgeplan get PRD-001 --json` confirmed active PRD-001 at `2026-08-01T22:32:40.828745+00:00`.
- Direct reads covered all 599 RFC lines, all 276 ADR lines, the active PRD lifecycle/numeric/entity/pipeline/RNG/diagnostic/acceptance clauses, and all findings in EVID-018/EVID-019.
- Frozen projection SHA-256 values were RFC `12d3e5331649169264c62cb6c1f3c62acef4cf06f4131b34d77790a8d42105db`, ADR `98659c9df93c8aff7195603cf67ec8962bf2de7401416820caf9677b8afad485`, and PRD `938dacd35e07adb0516e01aed233a8d6bebf580ef39a4b017f34a0478f9d3b03`.
- `forgeplan validate RFC-001` and `forgeplan validate ADR-001` each returned `PASS -- 0 error(s), 0 warning(s)`; those are structural checks, not an executability proof.
- `git diff -- <RFC> <ADR> <PRD>` produced no output at review time.

## Result

The revision closes the prior diagnostic/canonical split, mixed input module, deep-immutability, clock-domain, packaging, resource, error-owner, backpressure, performance-budget, C4, and pre-Green oracle-provenance findings. It also replaces the split lifecycle functions with one typed `advance` seam and provides substantially complete configuration, trace, event, snapshot, module, and test contracts. However, the remaining lifecycle/control and CLI ambiguities affect canonical bytes and live/headless equivalence, so the frozen revision still requires coder-authored behavior. The implementation-readiness verdict is BLOCKER.

## Findings

1. **BLOCKER — initial and control-state snapshots do not have a total state-value contract.** `GameState` always requires `rng_state`, `next_fire_tick`, `spawn_deadlines`, `cannon_angle_deg`, counters, and the other snapshot fields, while `initial_state(config)` is said to return START with “empty model values” and to seed PCG only when ENTER is accepted. START can instead accept ESC/CLOSE and must emit an exact canonical EXIT snapshot before any reset. The RFC never assigns the pre-start values that this snapshot serializes. It likewise does not say whether GAME_OVER→EXIT preserves the completed session index/model values or adopts the target control-slot session, while non-playing commands are addressed to `session+1`. Different choices yield different valid `GameState`, `CanonicalSnapshot`, hashes, and equality behavior. Freeze every field of the initial START state and the returned state/snapshot for all START and GAME_OVER exit rows, including whether PCG has a sentinel, unexpanded session seed, or expanded state. No coder can choose these canonical values.

2. **BLOCKER — the PLAYING exit snapshot contradicts the general non-playing snapshot rule.** The addressing section says “Non-playing snapshots use phase=0 and tick=-1,” but the PLAYING ESC/CLOSE table says it emits an EXIT snapshot “at phase 0/current tick”; the event table permits snapshot phase 0 or 10, and the snapshot section only says START/EXIT use tick -1 “where applicable.” Because EXIT is non-playing after the transition, both `tick=-1` and the current PLAYING tick are textually supported. The ADR repeats phase 0 but does not resolve the tick. Specify envelope tick, `CanonicalSnapshot.tick`, returned `GameState.tick`, session index, and `snapshot_of` result for each exit origin. Add byte goldens for START→EXIT, PLAYING→EXIT at tick 0 and later, and GAME_OVER→EXIT.

3. **HIGH — live lifecycle commands have no executable address-assignment rule.** The core requires START/GAME_OVER commands at `(target_session,-1)`, but the Pygame clock algorithm assigns every normalized event a nonnegative tick using `ceil(effective_capture_units / 1_000_000_000)` and only describes late clamping to `state.tick`. It never says how Enter/Esc/QUIT bypass that mapping in START/GAME_OVER, how the adapter derives the target session, or whether queued held-key events in a non-playing poll are discarded before ordinal construction. A conforming adapter can therefore emit an invalid clock-derived address or invent a special control-slot mapper. Define one normalization algorithm for every app state, including a mixed poll containing Enter plus held keys or multiple exit events, and freeze live-to-trace vectors for START, terminal GAME_OVER, restart, and exit.

4. **HIGH — headless completion after natural GAME_OVER is underspecified.** `--ticks` counts PLAYING calls and EOF while PLAYING continues empty ticks, but the trace contract does not define the outcome when natural GAME_OVER occurs before the requested PLAYING-call count and there is no next-session `-1` command. It also does not define whether `session_count` counts entered sessions, includes a final exit-only control slot, or how a START→EXIT trace is represented despite the rule that session 0 has an ENTER record. Choices include successful early completion, LifecycleError exit 2, implicit exit, or requiring another session; each changes output and process status. Freeze the trace/header invariants and headless state machine for these cases, with accepted and rejected byte fixtures.

5. **HIGH — the public CLI/output protocol remains an implementation choice.** The only shown invocation is `python -I -m operation_skyshield --headless --config ... --trace ... --ticks ...`. No exhaustive argument grammar fixes interactive versus headless mode, gameplay output destination/default, diagnostic-summary destination/default, overwrite behavior, external direction/schema/manifest selection, or the pairing of stdout BrokenPipe semantics with file atomic replacement. Yet the error table, source/wheel proof, and acceptance automation depend on those choices. Define exact flags, mutual exclusions, defaults, stdout/stderr/file ownership, path collision rules, and exit behavior so tests and packaging can invoke one contract without the coder inventing it.

6. **Resolved findings and residual empirical risk.** EVID-018 findings 1, 4, 5, 6, 8, and 9 and EVID-019’s module/C4/immutability concerns are materially resolved: CanonicalSnapshot excludes diagnostics; `input_trace.py` and `input_pygame.py` are split; public carriers are recursively immutable; the integer clock and fake-clock vectors are explicit; setuptools/importlib.resources/lock/license rules are fixed; and failure/performance budgets have owners and tests. Trace/event/config/snapshot semantics and independent pre-Green oracle governance are now detailed enough apart from the lifecycle/headless cases above. Real OS/Pygame event delivery, M1–M3 timing, accessibility, learnability, silhouette, balance, and original-expression remain appropriately deferred to candidate-bound independent Prove and are not the reason for this BLOCKER.

## Interpretation

This tactical draft Evidence informs RFC-001 only. It records an independent implementation-executability review of the exact frozen RFC/ADR revisions. It is not a Guardian decision, methodology score, Evidence activation, RFC/ADR activation, target edit, phase transition, build unlock, implementation authorization, source/test edit, or release approval. Resolve the four canonical lifecycle/trace issues and freeze the CLI contract, then dispatch a fresh reviewer against the new exact revision.

## Congruence Level Justification

`congruence_level: 3` is warranted because the review directly inspected the exact canonical RFC and ADR revisions, active PRD ground truth, prior independent findings, repository operating contract, reviewer template, public APIs/types, canonical protocols and bytes, module/dependency seams, clock mapping, immutability ownership, packaging, performance, error/output behavior, sequencing, and acceptance tests. The verdict rests on specific conflicting or absent executable behavior at public/canonical boundaries, not on unimplemented empirical proof.

