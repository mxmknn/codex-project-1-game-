---
depth: tactical
id: EVID-023
kind: evidence
last_modified_at: 2026-08-01T23:21:45.845607+00:00
last_modified_by: codex-mcp-client/0.146.0-alpha.9.2
links:
- target: RFC-001
  relation: informs
status: draft
title: Final Role B FPF ADI — RFC-001 closure gate against active PRD
---

# EVID-023: Final Role B FPF ADI — RFC-001 Closure Gate Against Active PRD

## Structured Fields

evidence_type: fpf_adi
verdict: contradicts
congruence_level: 3
confidence: 0.99
parent_id: RFC-001

## Evidence Identity

reviewer_identity: forgeplan_evidence_gatherer/role-b/rfc-001-final-adi-20260802-c
reviewer_role: independent Role B FPF ADI evidence-gatherer
generator_identity: forgeplan_creator/rfc_resolver
analysis_mode: independent_manual_fpf_adi
forgeplan_reason_status: unavailable_missing_llm_configuration
target_artifact_id: RFC-001
target_artifact_status: draft
target_artifact_depth: standard
target_updated_at: 2026-08-01T23:16:24.051576+00:00
target_projection_sha256: 88978b514cfcd9c28faae7b9ce8c325623f87d7d38b8b58d5c889615aa1a4dfb
related_adr_id: ADR-001
related_adr_status: draft
related_adr_updated_at: 2026-08-01T23:16:24.116178+00:00
related_adr_projection_sha256: be35b403e4cc70381000176f7003e748ed1817f7c375d48b7c20f6c6fe85353a
parent_prd_id: PRD-001
parent_prd_status: active
parent_prd_updated_at: 2026-08-01T22:32:40.828745+00:00
parent_prd_projection_sha256: 938dacd35e07adb0516e01aed233a8d6bebf580ef39a4b017f34a0478f9d3b03
prior_evidence_ids: EVID-018,EVID-019,EVID-020,EVID-022
prior_evidence_updated_at: EVID-018=2026-08-01T22:44:40.711939+00:00,EVID-019=2026-08-01T22:46:22.147570+00:00,EVID-020=2026-08-01T23:02:04.346790+00:00,EVID-022=2026-08-01T23:03:26.813120+00:00
review_verdict: BLOCKER
selected_hypothesis: Hypothesis 3 — known review findings are closed but the revised RFC conflicts with the active PRD canonical contract

## Measurement

Fresh independent Role B FPF Abduction–Deduction–Induction review of canonical RFC-001 at exactly updated_at 2026-08-01T23:16:24.051576+00:00 and canonical ADR-001 at exactly updated_at 2026-08-01T23:16:24.116178+00:00, against active PRD-001 at exactly updated_at 2026-08-01T22:32:40.828745+00:00. The canonical projections contained 725 RFC lines, 288 ADR lines, and 468 PRD lines. Role B also read the repository operating contract, the complete forgeplan_evidence_gatherer role template, and every finding in EVID-018, EVID-019, EVID-020, and EVID-022.

Observed revision-bound checks:

- forgeplan health was inspected before analysis. Its duplicate-Evidence and advisory phase findings are unrelated to this verdict.
- forgeplan get confirmed RFC-001 is draft/standard at 2026-08-01T23:16:24.051576+00:00, ADR-001 is draft/standard at 2026-08-01T23:16:24.116178+00:00, and PRD-001 is active/standard at 2026-08-01T22:32:40.828745+00:00.
- Frozen projection SHA-256 values were RFC 88978b514cfcd9c28faae7b9ce8c325623f87d7d38b8b58d5c889615aa1a4dfb, ADR be35b403e4cc70381000176f7003e748ed1817f7c375d48b7c20f6c6fe85353a, and PRD 938dacd35e07adb0516e01aed233a8d6bebf580ef39a4b017f34a0478f9d3b03.
- forgeplan_reason was attempted read-only for RFC-001 and returned unavailable because no LLM provider is configured. No configuration was changed and no Note was created. The complete manual ADI below supplies the required competing hypotheses, falsification, deductions, selection, and trade-offs.
- Direct comparison covered the lifecycle and immutable types, trace/event/snapshot/config protocols, live input mapping, headless completion state machine, CLI/resource/output contract, C4/module boundary, oracle sequencing, performance constraints, rollback, completion criteria, and all active-PRD canonical and diagnostic obligations implicated by the prior findings.

This review created and updates only this tactical draft Evidence. It does not validate, score, activate, phase-advance, link-mutate, or edit RFC-001, ADR-001, PRD-001, source, tests, or prior Evidence.

## Abduction — Competing Explanations

### Hypothesis 1 — The exact RFC and ADR are fully ready for guarded activation and all cited concerns are closed

Evidence:

- The revisions define one total initial_state/advance/snapshot_of lifecycle seam and exact START, PLAYING, GAME_OVER, and EXIT call-table behavior.
- PRESESSION_RNG_STATE is exactly zero; every exit origin has exact returned-state, envelope, snapshot, session, tick, RNG, and preservation semantics plus required golden vectors.
- Trace session_count, EOF at natural GAME_OVER, PLAYING-call budget, unreachable commands, explicit exits, and multi-session execution are exact.
- Pygame normalization is state-aware: lifecycle slots bypass the clock, target sessions are exact, mixed polls and multiple exits have one winner, held events are filtered, and vectors bind live-to-trace behavior.
- The CLI grammar, resource overrides/defaults, sink ownership, collisions, overwrite/no-clobber, atomic ordering, BrokenPipe branches, sanitized stderr, and process-status precedence are selected decisions.
- Earlier diagnostic separation, deep immutability, SDL-free headless import, C4, packaging, error ownership, performance budgets, and independent pre-Green oracle controls remain present.

Falsification:

- Falsified if any active PRD requirement and the RFC prescribe different canonical bytes or if a required diagnostic record remains undefined.
- Falsified if any EVID-018, EVID-019, EVID-020, or EVID-022 remediation is missing or contradictory at the pinned revisions.
- Falsified if a coder can make two materially different public-protocol choices while claiming conformance.

Deduction:

- The known cited review findings are substantively closed.
- However, direct active-PRD comparison reveals a byte-affecting event-token contradiction and an incomplete diagnostic-output mapping described under Hypothesis 3.
- Therefore this all-clear hypothesis is falsified.

### Hypothesis 2 — One or more EVID-018/019/020/022 findings remains open

Evidence:

- Those artifacts previously found split lifecycle ownership, mixed diagnostics/canonical bytes, incomplete protocols, shallow immutability, a mixed Pygame/headless input boundary, unrealizable clock assignment, circular goldens, incomplete packaging/output/performance contracts, undefined initial/exit projections, missing lifecycle address normalization, ambiguous headless completion, and an incomplete CLI.
- Any surviving item would independently prevent implementation readiness.

Falsification:

- Match each finding to an executable clause, exact algorithm, exhaustive schema, typed boundary, failure outcome, or mandatory fixture in the frozen RFC and ADR.
- Reject closure based only on goals or future intent.

Deduction:

- EVID-018 findings 1–9 are closed by separate CanonicalSnapshot/DiagnosticProjection types, exhaustive trace/event/snapshot/config contracts, one total lifecycle seam, split input modules with Pygame-absent proof, concrete immutable carriers/copy-freeze rules, integer clock equations and vectors, non-coder oracle provenance, pinned packaging/resources, and executable output/performance/error contracts. Its empirical residuals remain correctly deferred.
- EVID-019 findings 1–5 are closed by config-bearing advance returning StepResult, the exact 15-module dependency boundary, exhaustive canonical protocols, deep immutable publication, and corrected C4 L2/L3 models. Its empirical residuals remain correctly deferred.
- EVID-020 findings 1–2 are closed by PRESESSION_RNG_STATE=0 with normative START-exit bytes and state-aware START/GAME_OVER target-session -1 normalization with mixed-poll vectors.
- EVID-022 findings 1–5 are closed by total initial/control-state values, origin-specific exit envelope versus snapshot ticks, executable live lifecycle addressing, exact trace session_count/EOF/budget state machine, and exhaustive CLI/output grammar.
- No cited finding remains open at the pinned revisions. Hypothesis 2 is falsified.

### Hypothesis 3 — Known review findings are closed but the revised RFC conflicts with the active PRD canonical contract

Evidence:

- Active PRD-001 states that every child_release_denied payload contains child_type exactly parachutist or bomb in lowercase, with reason exactly global_cap or subtype_cap.
- RFC-001’s exhaustive canonical event table states that child_release_denied child_type is PARACHUTIST or BOMB in uppercase while retaining lowercase reason values.
- Both documents present these as exact canonical v1 payload semantics. The string case changes raw JSONL bytes, schema values, fixture bytes, event-schema digest, replay digest, and cross-baseline acceptance identity. A coder cannot conform to both exact contracts.
- Active PRD-001 also requires diagnostic output to record base seed, session index, effective session seed, PRNG identifier, configuration/direction/event-schema digests, exact build/revision, acceptance-manifest ID, and ordered events, and requires diagnostics to report detailed current model/cap/deadline/pending/score/cause fields.
- RFC-001 declares an exact DiagnosticProjection field list that omits base seed, session index, effective session seed, PRNG identifier as a direct run field, current simulation tick/time, difficulty, deadlines, pending-release count, score, side counts, last terminal cause, and ordered events. CandidateIdentity recovers some digests and identifiers but not the missing session/run/model fields. The requested diagnostic-summary sink has lifecycle and failure behavior but no exhaustive payload schema that closes this active-PRD requirement.

Falsification:

- Falsified if the RFC defines lowercase child_type bytes for child_release_denied, or if the active PRD permits uppercase values.
- Falsified if an exact RFC diagnostic-summary or DiagnosticProjection schema enumerates every active-PRD required field and ordered-event relationship without contaminating canonical gameplay bytes.
- Not falsified by future fixture work: pre-Green fixtures must consume an already coherent governed contract and cannot choose between contradictory normative values.

Deduction:

- At least two conforming implementations remain possible: one emits PRD-lowercase child_type values and another emits RFC-uppercase values. Their canonical bytes and digests differ.
- Diagnostic implementers must also choose whether and how to add omitted PRD-required fields and ordered-event linkage beyond the exact RFC projection.
- The architecture cannot pass its stated goal of preserving every active PRD-001 rule until RFC-001 and ADR-001 are revised coherently. This hypothesis is selected.

### Hypothesis 4 — The mismatch is harmless because enum case and diagnostics are implementation details

Evidence:

- Internal enum member names can be uppercase without determining serialized text, and gameplay events already carry ordered event records separately from a diagnostic summary.
- CandidateIdentity supplies several provenance digests.

Falsification:

- Determine whether the disputed values are only internal names or are explicitly listed as exact payload values in canonical v1.
- Determine whether the active PRD says diagnostics may omit the remaining fields or treat gameplay JSONL and diagnostics as an implicit aggregate.

Deduction:

- RFC-001 places uppercase values in the exhaustive canonical event payload table, not merely in an internal type declaration. PRD-001 separately places lowercase values in its canonical event requirement. JSON strings are case-sensitive.
- The RFC calls DiagnosticProjection exact and calls the CLI grammar exhaustive, yet no exact diagnostic payload adds the missing PRD fields. CandidateIdentity does not include session seed, session index, ordered events, or the omitted current model diagnostics.
- Treating either gap as an implementation detail would reintroduce coder choice at a canonical or required observability boundary. Hypothesis 4 is falsified.

## Prior-Issue Closure Matrix

### EVID-018 closure

1. Canonical versus diagnostic ownership — closed by separate types, encoder admissibility, and mutation-parity proof.
2. Trace/event/schema executability — closed for grammar, ordering, rejection, vocabulary, snapshot union, bytes, and fixtures; the newly found child_type PRD/RFC case conflict is a separate cross-artifact contradiction.
3. Lifecycle ownership — closed by total advance call table and StepResult.
4. SDL-free headless seam — closed by split modules and Pygame-absent subprocess proof.
5. Deep immutability — closed by immutable unions, tuples, FrozenObject, copy-freeze, and alias tests.
6. Clock mapping — closed by monotonic integer mapping, clamp/tie/late rules, and vectors.
7. Independent expected vectors — closed by non-coder Phase-0 oracle provenance.
8. Packaging/resources — closed by exact backend, pins, importlib.resources, manifests, and parity checks.
9. Performance/failure handling — closed by owners, budgets, backpressure, atomicity, cleanup, and failure injection.
10. Empirical residuals — correctly remain post-Build Prove work.

### EVID-019 closure

1. Lifecycle/reset signature — closed.
2. SDL-free module boundary — closed.
3. Canonical protocol completeness — closed within the RFC, but active-PRD congruence still fails on child_type case.
4. Immutable publication — closed.
5. C4 model — closed.
6. Empirical residuals — correctly deferred.

### EVID-020 closure

1. Pre-session RNG state and START-exit bytes — closed by sentinel zero, exact initial state, and normative bytes.
2. Live lifecycle control addressing — closed by state-aware target-session -1 normalization, poll winner/discard rules, and vectors.
3–5. Previously resolved architecture and empirical classifications remain intact.

### EVID-022 closure

1. Initial/control-state snapshot totality — closed.
2. PLAYING/START/GAME_OVER exit envelope and snapshot semantics — closed.
3. Live lifecycle address assignment — closed.
4. Headless natural-GAME_OVER/session-count/EOF/budget behavior — closed.
5. CLI/output protocol — closed.
6. Previously resolved findings and deferred empirical risk remain intact.

## Findings

1. BLOCKER — Active PRD and RFC require different canonical child_release_denied bytes. PRD-001 requires lowercase child_type values parachutist or bomb. RFC-001 requires uppercase PARACHUTIST or BOMB in its exhaustive canonical event table. Resolve the governed source of truth and revise RFC-001 and ADR-001 consistently, then freeze the selected exact event/schema/golden bytes. Do not let Phase-0 fixtures or implementation choose the case.

2. HIGH — The RFC’s exact DiagnosticProjection and diagnostic-summary contract does not carry the complete active-PRD diagnostic record. Add an exhaustive diagnostic summary/projection schema or explicitly map every required PRD field, including base seed, session index, effective session seed, current tick/time, difficulty, deadlines, pending releases, score, side counts, terminal cause, and ordered-event linkage. Keep this noncanonical and separate from CanonicalSnapshot.

## Induction — Selection

### Selected Hypothesis

Hypothesis 3 is selected. It best explains the complete evidence: every cited EVID-018/019/020/022 issue is closed at the exact frozen revisions, but the revised RFC still fails congruence with its active parent on one canonical byte value and one required diagnostic contract.

The final gate verdict for RFC-001 at 2026-08-01T23:16:24.051576+00:00 with ADR-001 at 2026-08-01T23:16:24.116178+00:00 is BLOCKER. Any revision change makes this Evidence stale and requires a fresh independent ADI.

## Result

BLOCKER / contradicts with confidence 0.99 and congruence_level 3.

The blocker is specification-level. It does not claim source, tests, fixtures, schemas, performance, platform behavior, accessibility, learnability, provenance, or release evidence exist or fail. No implementation or empirical certification was performed.

## Trade-offs

- Choosing lowercase preserves the active PRD’s explicit canonical payload; choosing uppercase may align with other RFC enum strings. Either choice is viable only after one governed cross-artifact contract is selected and made consistent.
- Expanding the diagnostic schema adds adapter and fixture surface, but preserves the PRD’s observability requirements without contaminating gameplay bytes.
- Keeping diagnostic records separate from CanonicalSnapshot preserves determinism; the repair should define linkage rather than merge adapter fields into canonical gameplay.
- Reopening the RFC/ADR delays activation, but prevents divergent event-schema and replay digests and avoids coder-authored observability behavior.
- The exact lifecycle, CLI, headless, clock, immutability, packaging, and oracle work can be retained; remediation is bounded to the canonical enum contract and diagnostic mapping plus affected fixtures.

## Interpretation

This tactical draft Evidence informs RFC-001 only. It is not a Guardian decision, methodology score, Evidence activation, target validation or activation, phase transition, Build unlock, implementation authorization, empirical candidate certification, or release approval. It authorizes no source, test, target, phase, prior-Evidence, or unrelated artifact mutation.

## Congruence Level Justification

congruence_level 3 is warranted because Role B directly inspected the exact canonical RFC revision, exact ADR revision, active PRD revision, all EVID-018/019/020/022 findings, the operating contract, Evidence role template, complete lifecycle/protocol/input/headless/CLI/diagnostic contracts, module/C4 boundaries, oracle sequencing, output/error/performance controls, risks, completion criteria, and rollback scope. The verdict rests on explicit cross-artifact normative text and case-sensitive canonical bytes, not on implementation or empirical assumptions.


