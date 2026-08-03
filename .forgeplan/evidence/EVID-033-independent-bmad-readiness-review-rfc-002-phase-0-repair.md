---
depth: tactical
id: EVID-033
kind: evidence
links:
- target: RFC-002
  relation: informs
status: draft
title: Independent BMAD/readiness review — RFC-002 Phase-0 repair
---

# EVID-033: Independent BMAD/Readiness Review — RFC-002 Phase-0 Repair

## Structured Fields

evidence_type: audit
verdict: contradicts
congruence_level: 3
confidence: 0.99
parent_id: RFC-002

## Review Metadata

reviewer_identity: rfc-reviewer/bmad-readiness-20260802-a
reviewer_role: BMAD/readiness
generator_identity: forgeplan_creator/rfc-002-phase0-repair-author
reviewed_artifact_id: RFC-002
reviewed_artifact_updated_at: 2026-08-02T10:06:34.890945+00:00
reviewed_artifact_projection_sha256: e548a274009c225c4a40ff72b265255a8b559fabc90c36b97f5b45b9355b4264
parent_prd_id: PRD-001
parent_prd_status: active
parent_prd_projection_sha256: 88b512ed16c303bb643bc69933eaaaaa864a1d7c83f646a8aa0dd34bdf0c8f45
blocker_evidence_id: EVID-032
blocker_evidence_projection_sha256: 81d5fa1e70410f5d3c097a6223a4c155cd859caed2798c435add12da08a790b3
review_verdict: BLOCKER

## Measurement

Independent Role B BMAD/readiness review of the exact frozen RFC-002 revision above against active PRD-001 and the four Phase-0 byte-authority blockers in EVID-032. The reviewer did not author RFC-002 and is distinct from the architect, ADI reviewer, Guardian, Phase-0 oracle, and coder roles.

Ground truth and reproducible checks:

- Read AGENTS.md, the complete forgeplan-audit and forgeplan-methodology-check skill instructions, the full 924-line RFC-002 projection, the full active PRD-001 projection, and the full EVID-032 blocker report.
- `forgeplan health` reported RFC-002 as draft and PRD-001 as active. `forgeplan get RFC-002 --json` returned the frozen `updated_at` above. `forgeplan validate RFC-002 --json` returned PASS with 0 errors and 0 warnings.
- `python3 .codex/forgeplan-methodology-gate.py RFC-002 --mode methodology` returned S10 0/2, S11 0/2, S12 2/2, S13 2/2, aggregate 50%, BLOCKER. This is expected before qualifying active ADI/reviewer Evidence and does not certify activation readiness.
- Extracting the exact Appendix A source without the Markdown delimiter newline produced 9780 bytes and SHA-256 `918452cf6aa74dbdb58aedbabca13cb3385fd5a92124071a0b9dd3b8b8b63f28`, matching RFC-002. Executing the listing reproduced all five declared schema lengths and SHA-256 values. The available interpreter was CPython 3.14.3, so this execution is a consistency check, not a substitute for the mandated CPython 3.12.10 oracle run.
- Extracting the exact help block including final LF produced 1091 bytes and SHA-256 `0c6f9ad8ab362d896c88ed7a7c1ffa3578cb1305391f674a7f036440c7f341cf`, matching RFC-002.
- Static cross-check covered PRD acceptance scenarios AC-01 through AC-13, C4 L1/L2/L3, the exact 15-module boundary, deterministic schemas/manifests/errors/help, lifecycle and failure paths, security/privacy/accessibility obligations, observability, rollback, and Phase-0 oracle independence.
- No activation, RFC/PRD/EVID-032 edit, pipeline mutation, source/test write, score mutation, or empirical candidate certification was performed. The only intended mutations are this draft Evidence and its `informs` relation to RFC-002.

## Result

BLOCKER. RFC-002 fixes the four underdetermination categories identified by EVID-032, but its authoritative `events-v1` generator contradicts its own normative event table and the required canopy-open lifecycle. A complete Phase-0 oracle can reproduce the declared schema bytes, yet those bytes reject a mandatory valid phase-4 event. Green and activation readiness therefore remain blocked until a governed RFC revision repairs the schema and republishes its exact source length/digest plus the changed `events-v1` length/digest.

## Findings

1. **BLOCKER — authoritative events-v1 bytes reject the mandatory phase-4 canopy-open event.** RFC-002's event table defines `body_state_changed` as `body/projectile-or-null`: a CANOPY_OPEN transition in phase 4 has the body in `entity_seq` and no projectile, so `target_seq` must be JSON null; a CANOPY_HIT transition in phase 5 uses the projectile sequence. Appendix A instead constructs this entire event branch with `ev(...,"int","int")`, which makes `target_seq` a nonnegative integer for both phases. Because Appendix A and its digest-bound output are authoritative, an implementation cannot both emit the required phase-4 event and validate against `schemas/events-v1.json`. This directly contradicts RFC-002's own exhaustive event contract, PRD-001 canopy-opening semantics, AC-03/AC-04 traceability, and H5's claim that the frozen oracle is usable without coder choice.

2. **PASS — the four original EVID-032 underdetermination categories are otherwise materially closed.** Appendix A selects one deterministic generator, runtime, encoder, source length/digest, and five output lengths/digests; the fixture manifest fixes top-level and row shapes, ordering, path/timestamp constraints, derivation domains, byte encoding, and digest ownership; the sanitized error record fixes closed enums, mapping, record-index/tick policy, and mandated rejection names; and the help block fixes exact bytes and digest. An independent oracle no longer has to invent those four protocol families. This pass does not override Finding 1 because the selected event schema is internally unsatisfiable for one required event.

3. **PASS — product traceability and architecture boundaries are substantive.** RFC-002 preserves the active PRD's lifecycle, deterministic integer/PCG rules, collision/cap/terminal ordering, exact control and replay seams, and AC-01..13 proof plan. C4 L1 shows the local player/tester/OS context, L2 correctly represents one executable plus a read-only artifact store, and L3 plus the exact 15-module list assigns CLI, adapters, pure core, canonical events, diagnostics, outputs, and Pygame isolation to testable ownership boundaries. The methodology script's C4 N/A result is a detector limitation, not absence of diagrams.

4. **PASS — failure, security, accessibility, observability, and rollback coverage are not the blocker.** The RFC defines fail-closed parsing/resource validation, closed sanitized stderr, exit precedence, collision-safe paths, no-clobber/atomic temp behavior, BrokenPipe branches, no network/eval/pickle/shell/persistence, headless Pygame absence, non-audio/non-color accessibility and independent post-Build checks, candidate-bound diagnostics, and tuple-wide rollback with revalidation. Empirical M1-M3, performance, learnability, silhouette, provenance/licensing, and original-expression outcomes are correctly deferred to independent Prove evidence.

5. **Required remediation is narrow and byte-affecting.** Split `body_state_changed` into two schema branches or use a conditional/union that permits exactly `target_seq:null` for phase 4/CANOPY_OPEN and a nonnegative projectile sequence for phase 5/CANOPY_HIT, while preserving the exhaustive payload/state constraints. Then recompute and freeze the Appendix A source bytes/digest and `events-v1.json` bytes/digest under CPython 3.12.10. A fresh independent Phase-0 oracle and fresh revision-bound reviews are required; this Evidence becomes stale after that revision.

## Acceptance Traceability

| Area | RFC-002 coverage | Review outcome |
|---|---|---|
| AC-01/02 lifecycle, controls, restart/exit | `initial_state/advance`, trace addressing, exact control bytes | PASS except schema blocker affects valid gameplay stream validation |
| AC-03/04 canopy/body transitions | phase order, event vocabulary, collision matrix | BLOCKER: phase-4 `body_state_changed` cannot validate |
| AC-05..09B scoring, landing, terminal, spawn/caps | preserved PRD rules, ten-phase owner, exact payloads | PASS at artifact level |
| AC-10 deterministic replay | canonical resources, PCG/Q, trace and output contracts | BLOCKED transitively by invalid authoritative event schema |
| AC-11..13 performance/accessibility/independent Prove | explicit test/provenance plans and candidate binding | Properly deferred to post-Build Evidence |

## Interpretation

This tactical draft Evidence informs RFC-002 only. It is not an activation, Guardian decision, pipeline transition, build unlock, source/test authorization, or release certification. It must not be activated as supporting PASS Evidence while `review_verdict: BLOCKER`. Any RFC-002 revision invalidates this revision-bound review and requires a fresh independent reviewer.

## Congruence Level Justification

`congruence_level: 3` is warranted because the review directly inspected the exact frozen RFC-002 revision, active PRD-001, EVID-032, graph/lifecycle validation, C4/module boundaries, and executable byte-generating clauses. The blocker is reproduced from the authoritative generator call and the normative event table in the same target context; it is neither speculative nor implementation-derived.

