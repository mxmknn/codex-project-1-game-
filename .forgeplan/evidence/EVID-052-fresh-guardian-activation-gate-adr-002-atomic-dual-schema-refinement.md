---
depth: tactical
id: EVID-052
kind: evidence
links:
- target: ADR-002
  relation: informs
status: active
title: Fresh Guardian activation gate — ADR-002 atomic dual-schema refinement
---

# EVID-052: Fresh Guardian Activation Gate — ADR-002 Atomic Dual-Schema Refinement

## Structured Fields

evidence_type: guardian_activation_gate
verdict: supports
congruence_level: 3
confidence: 0.998
parent_id: ADR-002

## Guardian Metadata

reviewer_role: guardian
reviewer_identity: forgeplan_guardian/adr002-activation-20260803-c
generator_identity: forgeplan_creator/adr002-dual-schema-repair
guardian_verdict: PASS
review_verdict: PASS
reviewed_artifact_id: ADR-002
reviewed_artifact_status: draft
reviewed_artifact_depth: standard
reviewed_artifact_updated_at: 2026-08-03T19:55:30.611682+00:00
reviewed_artifact_projection_sha256: bd6e045ebd718a861c3e03d34b091036dabd938de57307856fd42c9a9126e9a5
active_prd_id: PRD-001
active_rfc_id: RFC-003
active_role_b_evidence_id: EVID-050
active_oracle_evidence_id: EVID-051
stale_blocker_evidence_id: EVID-048
stale_oracle_evidence_id: EVID-049
candidate_conformance_status: BLOCKED_UNTIL_ATOMIC_IMPLEMENTATION

This Guardian is fresh and independent of the Role D ADR author, the EVID-050 BMAD reviewer, the EVID-051 oracle reviewer and generator, the implementation coder, candidate verifier, and prior Guardians. It reviewed only the exact frozen draft ADR-002 revision above and made no ADR, PRD, RFC, source, test, resource, pipeline, phase, score, or activation mutation. The only intended mutation is this draft Evidence plus its `informs` relation to ADR-002.

## Measurement and Reproduction

- `forgeplan health` reported the repository state without changing it. `.codex/forgeplan-pipeline.py status` returned `phase=build`, `dev_unlocked=true`, `prd_id=PRD-001`, and `rfc_id=RFC-003`.
- `forgeplan get ADR-002` returned draft/standard with exact `updated_at=2026-08-03T19:55:30.611682+00:00`. `forgeplan validate ADR-002 --json` returned PASS with 0 errors and 0 warnings.
- `python3 .codex/forgeplan-methodology-gate.py ADR-002 --mode methodology` returned S10 2/2, S11 2/2, S12 2/2, S13 2/2, C4 2/2, aggregate 10/10 = 100%, verdict PASS.
- `forgeplan graph --json` showed `ADR-002 based_on PRD-001`, `ADR-002 refines RFC-003`, and `EVID-048/049/050/051 informs ADR-002`. EVID-050 and EVID-051 are active and valid 0/0; EVID-048 and EVID-049 are drafts bound to the stale revision `2026-08-03T19:45:55.151410+00:00`.
- The exact EVID-051 Appendix-A source was extracted without editing and run under its bound CPython 3.12.10 arm64 runtime. It was 9989 UTF-8/LF bytes with SHA-256 `2ac0fe273833bae7e959be981d7b06b3f960ead9143c572618764f815517a5ca` and reproduced all five schema lengths/digests. In particular, `events-v1.json` was 25063 bytes / `c88f5d2d6ed387ad21ae22afd4a22c1c932cd749df0eefdfb30d8b8f72f86fb3`; `snapshot-v1.json` was 8827 bytes / `795848a402ae8044c8a7d75a4c9e74376b41af1081c22f7066e661739b36b273`.
- The complete EVID-051 Appendix-H oracle source was 32074 UTF-8/LF bytes with SHA-256 `ca3483741b69ab1879f8f9b7af69d598d03291a0c4707b884280c6b282014a1e`. Executing its deterministic pack logic under CPython 3.12.10, including physical 67,108,864/67,108,865-byte boundary constructions, reproduced 84 rows, 21615 manifest bytes, 45435 materialized fixture bytes, and manifest SHA-256 `11541143207f93a3b8ee97d9d04f3a70b39fa425a929a3af7b5b6c2135f29536`.
- The same run reproduced the four changed payload digests: boundary fixture `85ee4b51d48cf6ed3a8e8eeef568f526b88882a7dd37b08b73fecc1dc3afa76f`, pending gameplay fixture `c9a3e836edd71f9c6930502f0fc5e1407bb19833848993fdaef3e41be948b355`, events schema `c88f5d2d6ed387ad21ae22afd4a22c1c932cd749df0eefdfb30d8b8f72f86fb3`, and snapshot schema `795848a402ae8044c8a7d75a4c9e74376b41af1081c22f7066e661739b36b273`.
- Direct candidate hashing confirmed it is intentionally still on the old tuple: events `7343916ba3519313793151eaec6a0cdedb06750d0abe16c4480d8ad20b579169`, snapshot `aacbef7b7c1ddd9c6b1dbe19e1de6dff456f75b93d30eaa55dc33e7d80577049`, fixture manifest `f58edb1797a62853bab948d58a159d79a3272f4cc7dc8247d60af1f71fbd43f0`, boundary fixture `f4745de185975ea56b6aee5700784407166c9bb877b99bc38f470839f5a5a21d`, and pending gameplay fixture `01c3382cdedbfd982830765c4f9533c07a6c1da8b908660c081fcd545aa16b34`.

## Findings

1. **PASS — D1 is the minimal parent-independent release repair required by PRD-001.** The signed Q16 `child_vel_x_q` is captured once after phase-4 aircraft movement and is sufficient for the next-tick phase-3 attempt even when the parent is removed by a projectile or phase-8 culling. Bombs preserve exact signed horizontal velocity in both directions; Parachutists carry explicit zero horizontally and configured vertical fall velocity. Phase 3 performs no parent lookup, fallback, reconstruction, or gameplay RNG draw. Sorting, cap precedence, denial counters, event order, one-attempt semantics, and live-parent `Spent` behavior remain unchanged.

2. **PASS — D2 closes the complete dual-schema cascade that blocked the earlier revision.** The amended pending object is consumed directly by snapshot-v1 and embedded as the complete snapshot branch inside events-v1. ADR-002 now requires both schema bytes and both fixture copies, all affected manifests, both CandidateIdentity digest fields, the non-empty-pending snapshot event/gameplay fixture, parity tests, and old-evidence invalidation to move atomically. This directly resolves EVID-048; EVID-049's snapshot-only oracle is correctly excluded as revision-stale.

3. **PASS — EVID-051 is exact and independently reproducible.** The schema generator source hashes, all schema byte lengths/digests, 84-row manifest length/digest, four changed payloads, signed D1 vectors, and physical D3 boundary results reproduce under the normative CPython 3.12.10 runtime. Expectations derive from the governing generator plus ADR edit rather than candidate output.

4. **PASS — D3 freezes a deterministic and bounded admission seam.** `67108864` is both production default and hard maximum; no CLI/config/environment override is added. `input_trace.py` owns size-first validation and LF-derived record indexing; `cli.py` owns a bounded read of at most L+1, dispatch, and sanitized exit mapping. The byte at L+1 is not decoded and cannot outrank `TRACE_SIZE_LIMIT`.

5. **PASS — C4 and lifecycle wiring are complete.** L1 shows the local player/tester, system, and OS/SDL boundary. L2 places D3 before model construction and traces D1 through model/simulation to canonical snapshot/events resources. The artifact is correctly `based_on` active PRD-001 and `refines` active RFC-003, and applicable methodology coverage is 100% including C4.

6. **PASS with enforced implementation block — activation is planning authorization, not candidate certification.** The current model lacks `child_vel_x_q`, phase 3 still consults a live Bomber and falls back to zero, canonical serialization/resources/manifests retain old bytes, and CLI trace input is read before the parser's size gate rather than through the required bounded L+1 seam. Therefore no current source/resource candidate may be certified. After ADR activation, Role C must implement D1/D2/D3 and the entire schema/fixture/CandidateIdentity cascade as one atomic candidate; a distinct verifier and Guardian must then audit it.

## Competing Hypotheses

### Hypothesis 1 — The repaired ADR is activation-ready while the current candidate remains blocked

Prediction: methodology and independent evidence pass for the frozen planning revision, exact oracle bytes reproduce, but direct candidate hashes and code inspection remain on the old contract. All observations match. Selected.

### Hypothesis 2 — Updating snapshot-v1 alone is sufficient

Prediction: events-v1 remains byte-stable. Falsified mechanically because Appendix A embeds the full snapshot object in the events snapshot branch; the reproduced events document grows from 24951 to 25063 bytes and changes digest.

### Hypothesis 3 — Existing code may be accepted before the atomic resource cascade

Prediction: the candidate already binds captured velocity and the new schema/manifest tuple. Falsified by direct inspection and hashing. Candidate conformance remains blocked until implementation plus independent audit.

## Guardian Verdict

**PASS / supports at CL3 for guarded activation of exact ADR-002 revision `2026-08-03T19:55:30.611682+00:00`.** Activate this Evidence only after explicit user approval, rerun the deterministic activation gate, then activate ADR-002 only if the revision is unchanged and the gate remains 100%. Do not treat this PASS as implementation, test, candidate, or release certification.

## Residual Risks and Required Next Gate

- The atomic implementation must update model, simulation, serialization, both packaged schemas, both schema fixture copies, the two changed non-schema fixtures, the complete manifest, all CandidateIdentity bindings, bounded CLI reading, and their tests without mixing old/new bytes.
- Evidence bound to the old snapshot/events/fixture tuple cannot certify the repaired candidate.
- Source/editable and clean-wheel parity, full tests, D1 parent-removal vectors, D3 exact-limit/L+1 precedence, CandidateIdentity consistency, and a frozen-diff independent audit remain mandatory after implementation.
- Rollback is the ADR-defined complete tuple restoration; partial rollback is inadmissible.

## Congruence Level Justification

CL3 is warranted because this Guardian directly inspected the exact target revision, active governing PRD/RFC, active independent Role B and oracle Evidence, stale blockers, deterministic methodology output including C4, exact schema and 84-row pack generators under the normative runtime, physical D3 boundaries, current candidate code, and raw candidate resource hashes. The PASS is revision-bound, independently falsifiable, and explicitly separates planning activation from candidate certification.



