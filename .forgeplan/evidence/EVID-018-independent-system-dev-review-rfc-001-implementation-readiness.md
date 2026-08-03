---
depth: standard
id: EVID-018
kind: evidence
last_modified_at: 2026-08-01T22:44:40.725996+00:00
last_modified_by: codex-mcp-client/0.146.0-alpha.9.2
links:
- target: RFC-001
  relation: informs
status: draft
title: Independent system-dev review — RFC-001 implementation readiness
---

# EVID-018: Independent system-dev review — RFC-001 implementation readiness

## Structured Fields

evidence_type: audit
verdict: contradicts
congruence_level: 3
confidence: 0.99
parent_id: RFC-001

## Review Metadata

reviewer_identity: rfc-reviewer/system-dev-20260802-a
reviewer_role: system-dev
generator_identity: forgeplan_creator/architecture
reviewed_artifact_id: RFC-001
reviewed_artifact_updated_at: 2026-08-01T22:40:17.741077+00:00
review_verdict: BLOCKER

## Measurement

Fresh independent Role B system-development review of canonical draft RFC-001 at the exact frozen revision above. The reviewer did not generate or edit RFC-001, PRD-001, ADR-001, source, or tests. Ground truth included active PRD-001 at `updated_at = 2026-08-01T22:32:40.828745+00:00` and draft ADR-001 at `updated_at = 2026-08-01T22:40:17.786755+00:00`.

Observed checks:

- `forgeplan health` returned a usable repository with no active claims or stale drafts; its duplicate-Evidence and phase-advisory findings do not alter this RFC review.
- `forgeplan get RFC-001` returned status `draft`, depth `standard`, and exact `updated_at = 2026-08-01T22:40:17.741077+00:00`.
- `forgeplan get PRD-001` returned status `active` and exact `updated_at = 2026-08-01T22:32:40.828745+00:00`.
- `forgeplan get ADR-001` returned status `draft` and exact `updated_at = 2026-08-01T22:40:17.786755+00:00`.
- Direct inspection of `.codex/agents/forgeplan-reviewer.toml` confirmed Role B independence and the one-draft-Evidence constraint.
- Direct inspection of all 499 RFC lines, the active PRD's relevant numeric/entity/pipeline/RNG/diagnostic/acceptance clauses, and all 170 ADR lines traced public types, public calls, module dependencies, headless/Pygame boundaries, canonical artifacts, build sequencing, tests, failure handling, performance, and rollback.

## Result

RFC-001 is not implementation-ready at this frozen revision. Its high-level architecture, ten-phase decomposition, deterministic arithmetic, cap semantics, error policy, and red-green sequencing are strong, but several public contracts admit materially different conforming implementations. In particular, the gameplay snapshot currently mixes diagnostic ownership into a canonical byte stream, the canonical trace/event protocols are not fully specified, and application lifecycle ownership is split without executable semantics. These gaps affect the acceptance oracle itself and therefore cannot safely be delegated to the coder.

## Findings

1. **BLOCKER — canonical gameplay bytes and diagnostic state have conflicting ownership.** `RenderSnapshot` publicly contains `diagnostic_view`; `StepResult` returns that snapshot; `encode_snapshot(snapshot)` is public; and phase 10 writes one snapshot into canonical gameplay JSONL. Elsewhere the RFC and ADR require timing/FPS/overlay diagnostics to remain adapter-only and never affect canonical gameplay output. The contract does not say whether `diagnostic_view` is excluded from `encode_snapshot`, whether it must be a pure model-derived projection, or whether two snapshot types exist. Including it makes canonical bytes depend on wall-clock/render cadence; excluding it makes the declared public snapshot incomplete and requires an undocumented encoder rule. Remediation: separate a pure canonical/model snapshot from an adapter diagnostic projection, enumerate the exact serialized snapshot payload, and test that every timing/overlay mutation leaves canonical bytes unchanged.

2. **BLOCKER — the canonical input trace and event/schema contracts are not executable.** The RFC names `TickCommand`, a trace parser, `schemas/events-v1.json`, canonical encoders, and golden replay, but it does not define the trace file grammar/encoding, required header or candidate identity, ordering of equal-tick commands, duplicate/conflicting key transitions, tick bounds, EOF behavior, multi-session behavior, or exact rejection rules. It also does not enumerate the complete canonical event vocabulary and payload fields for state transitions, admitted spawns, scheduled-spawn denials/retries, hits, scoring, landings, culls, terminal selection, and snapshots. Only the envelope and the child-denial payload are substantially fixed. A coder would have to author both the protocol and its oracle, so two implementations can satisfy the prose yet produce different v1 bytes. Remediation: freeze checked-in trace/event schemas and byte-level golden fixtures before core implementation, including exact examples for nulls, enums, Unicode escaping, ordinals, terminal snapshots, invalid records, and multi-command ticks.

3. **BLOCKER — lifecycle ownership and tick semantics are split across incompatible public seams.** The public API exposes both `transition_app(state, commands) -> GameState` and `step(state, commands, config) -> StepResult`; the architecture assigns state-machine ownership to `simulation.py` but process lifecycle to `app.py`; and detailed `STEP` pseudocode is defined only for a PLAYING tick. The RFC does not specify whether `step` accepts START/GAME_OVER, whether ENTER/ESC/CLOSE are consumed by `transition_app` before or after `step`, where transition events and snapshots are emitted, whether START→PLAYING runs tick 0 in the same call, how EXIT interrupts a tick, or how `run_headless` replays restarts. Returning only `GameState` from `transition_app` also loses the canonical events/snapshot expected from state changes. Remediation: define one authoritative transition/step state machine with an exact per-state call table and return type, tick increment point, command validation/consumption rules, terminal freeze behavior, and headless equivalence vectors.

4. **HIGH — the claimed SDL-free headless seam crosses a mixed Pygame module.** `input.py` owns both Pygame timestamp capture and trace parsing, while `headless.py` depends on the trace side of `input.py`; the RFC simultaneously says headless skips Pygame entirely. Without an explicit split or mandatory lazy import, a natural implementation imports Pygame in the headless process and makes the no-Pygame/import-boundary test ambiguous. The dependency statement also says `app/headless -> input + simulation + output adapters`, which can pull renderer/diagnostic dependencies into headless transitively. Remediation: define separate Pygame and trace command-source modules, or specify import-time constraints and a subprocess test proving `python -m ... --headless` never imports `pygame` and succeeds with Pygame absent.

5. **HIGH — “frozen dataclass” does not establish deep immutability or alias ownership.** `GameState.entities_by_seq`, pending releases, deadlines, counters, event payloads, and diagnostic/render collections are not assigned concrete immutable container types. A frozen dataclass can still expose mutable dictionaries/lists, and shallow reuse between old/new state can mutate prior snapshots or golden replay inputs. “Mutable collections are created inside one step and never exposed” is an invariant, not an executable representation contract. Remediation: specify persistent tuples/frozen mappings or copy/freeze rules at every public boundary, payload value restrictions, equality/serialization behavior, and alias-mutation tests that retain old states and results across subsequent steps.

6. **HIGH — input timestamp pseudocode lacks a realizable clock-domain and ordering algorithm.** “Capture Pygame events with monotonic timestamps” and assign them to the first tick start not earlier than capture time does not define whether timestamps are SDL event timestamps or poll-time stamps, how they are converted to the accumulator epoch, how queued events are ordered when timestamps tie, or what happens after the 250 ms clamp creates simulation/real-time divergence. Pygame event availability is platform-dependent, so this is the ADR's stated weakest link and directly affects NFR-004. Remediation: define the exact clock source, epoch, rational/integer time units, queue ordering key, boundary equation, clamped-time policy, and fake-clock vectors at just-before/equal/just-after tick boundaries and multi-step catch-up.

7. **HIGH — golden tests are planned before their independent expected vectors exist.** Phase 1 asks the implementer to add PCG, Q-multiply, direction-digest, event-byte, and replay goldens while also implementing the corresponding algorithms and canonical artifacts. No concrete seed/output vectors, bounded rejection vector, Q1.30 digest, trace fixture digest, schema digest, or expected JSONL bytes are fixed in the RFC. Tests generated from the same implementation can preserve a shared defect and do not close H1/H4. Remediation: record reviewed constants and byte fixtures before Green work, with provenance or an independently derived oracle, and make candidate artifact digests explicit inputs to the test suite.

8. **MEDIUM — packaging and asset resolution are deferred past the point where tests need stable paths.** The RFC names `pyproject.toml`, an unspecified lock/constraints file, three repository-relative canonical assets, system-font fallback, and a later build-digest procedure. It does not choose a build backend, installed-resource lookup rule, default CLI paths, source-tree versus installed-package behavior, lock generation/verification command, or asset/license manifest schema. This can make headless and packaged/source-release runs load different bytes. Remediation: decide the minimal packaging/resource contract before fixture creation; verify both a clean installed artifact and source checkout resolve identical canonical bytes; keep optional sound explicitly absent unless its manifest is complete.

9. **MEDIUM — performance and failure handling are directionally sound but need executable budgets and sinks.** The 200-entity cap bounds work and incremental JSONL avoids unbounded retention, but no per-phase budget, collision worst-case benchmark, output-backpressure policy, disk-full/stdout-broken-pipe behavior, or diagnostics-sink failure policy is specified. “Best effort” internal-error output and “fsync when supported” can yield different exits or duplicate records without a designated error owner. Remediation: bind exception-to-exit mappings and single-error ownership to the CLI/app boundary, define atomic-writer cleanup and stdout behavior, and add deterministic stress fixtures plus per-baseline interactive measurement without making performance counters canonical gameplay fields.

10. **Resolved strengths and residual risk.** The RFC faithfully carries the PRD's integer movement, PCG transition, bounded rejection, admitted-spawn call order, one-shot pending release, global-before-subtype cap precedence, immediate removal, collision ordering, ground crossing, and terminal precedence. Its phase order, one-way architectural intent, source-release rollback, and Build→Headless→Pygame sequencing are appropriate. Residual empirical risks—58 FPS on M1–M3, cross-platform interactive event timing, UI accessibility, learnability, and original-expression review—are correctly deferred to candidate-bound Prove, but the blockers above must be resolved before a coder can build the acceptance oracle without inventing public behavior.

## Interpretation

This tactical draft Evidence informs RFC-001 only. It records an independent implementation/testability review of the exact frozen revision. It is not a Guardian decision, methodology score, Evidence activation, RFC/ADR activation, phase transition, build unlock, implementation authorization, target edit, source/test edit, or release approval.

## Congruence Level Justification

`congruence_level: 3` is warranted because the reviewer directly inspected the exact canonical RFC revision, active PRD ground truth, related ADR, repository operating contract, Role B template, module/dependency design, complete pseudocode, acceptance mappings, and downstream proof requirements. The BLOCKER verdict follows from contradictions and omissions in public/canonical contracts rather than absent empirical results.

