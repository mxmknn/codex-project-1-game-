---
depth: tactical
id: EVID-050
kind: evidence
links:
- target: ADR-002
  relation: informs
status: active
title: Fresh BMAD architecture review — ADR-002 dual-schema repair
---

# EVID-050: Fresh BMAD/Architecture Review — ADR-002 Dual-Schema Repair

## Structured Fields

evidence_type: audit
verdict: supports
congruence_level: 3
confidence: 0.995
parent_id: ADR-002

## Review Metadata

reviewer_role: bmad-architecture-reviewer
reviewer_identity: adr-reviewer/bmad-architecture-20260803-b
generator_identity: forgeplan_creator/adr002-dual-schema-repair
review_verdict: PASS
reviewed_artifact_id: ADR-002
reviewed_artifact_updated_at: 2026-08-03T19:55:30.611682+00:00
reviewed_artifact_status: draft
reviewed_artifact_projection_sha256: bd6e045ebd718a861c3e03d34b091036dabd938de57307856fd42c9a9126e9a5
parent_prd_id: PRD-001
parent_prd_status: active
parent_prd_projection_sha256: ac84fa831fdf5d389477657c3faaedd9ae6305c08e571e6428d7e67100a9e86f
parent_rfc_id: RFC-003
parent_rfc_status: active
parent_rfc_projection_sha256: 33a7d361a2565e51d6b6341230bfc6f12e3c6efc419363997901587ca279fbe3
prior_blocker_evidence_id: EVID-048
prior_blocker_projection_sha256: 64f02fccdf9bb50fc219711e4c0dfb1883bbc8c47bd15ca099d0801b18452a9f
stale_oracle_evidence_id: EVID-049

## Measurement

Fresh independent Role B re-review of frozen repaired ADR-002 revision `2026-08-03T19:55:30.611682+00:00` against active PRD-001/RFC-003, prior blocker EVID-048, stale snapshot-only EVID-049, and the current Wave-2 implementation boundaries. The reviewer did not author the ADR or implementation and is distinct from the generator, oracle, Guardian, and future coder/verifier.

- `forgeplan log ADR-002` records a new body revision at 19:55 after the EVID-048 review. `forgeplan get ADR-002 --json` returns the exact draft revision above. `forgeplan validate ADR-002 --json` returns PASS with 0 errors and 0 warnings.
- Direct clause tracing verified that the amended `pending` object flows into `snapshot-v1` and the embedded `events-v1` snapshot branch through the exact RFC Appendix-A generator.
- Every EVID-048 cascade item was located in D2, Required Migration and Tests, Consequences, C4 L2, Rollback, Preconditions/Postconditions, and Affected Files.
- EVID-049 remains draft and is explicitly declared revision-stale and snapshot-only; ADR-002 requires a new oracle bound to this repaired revision before implementation or audit unlock.
- Current code was used only to confirm the stated D1 live-parent fallback and D3 unbounded CLI read gaps remain the bounded implementation targets. No source/test/resource/ADR/RFC/PRD/pipeline mutation or activation was performed. The only intended mutations are this new draft Evidence and its `informs` relation to ADR-002.

## Result

PASS. The repaired ADR-002 fully closes EVID-048. D2 now treats `child_vel_x_q` as one atomic dual-schema re-freeze affecting the exact Appendix-A generator, snapshot-v1, embedded events-v1, both resource copies, manifests, both CandidateIdentity schema digests, pending-containing snapshot/event/gameplay/replay fixtures, parity tests, evidence invalidation, C4 ownership, affected files, and rollback. D1 and D3 remain deterministic, minimal, and compatible with the active product contract without expanding public CLI or gameplay configuration.

This PASS supports only the frozen planning decision. Fresh oracle Evidence, methodology coverage, Guardian review, explicit approval, and guarded activation remain required before source/test mutation.

## Findings

1. **PASS — EVID-048 dual-schema blocker is closed mechanically.** D2 names the exact generator edit (`pending.child_vel_x_q:I64`) and explicitly follows its two consumers: direct `snapshot-v1` and the complete snapshot object embedded by `ev("snapshot", [0,10], snapshot)` in `events-v1`. It requires fresh authoritative lengths, bytes, and SHA-256 values for both schemas under the normative CPython runtime and forbids mixed old/new tuples.

2. **PASS — the full re-freeze cascade is now complete.** Both packaged schemas and both fixture/oracle schema copies must change; fixture/release/acceptance/candidate/diagnostic/run manifest rows must follow; `CandidateIdentity.snapshot_schema_digest` and `.event_schema_digest` must both change; pending-containing canonical snapshots, snapshot events, gameplay JSONL, full replay, and related digests must be refreshed; source/editable-versus-wheel parity must cover all of them; and all Evidence bound to either old schema, the old fixture manifest, or affected replay bytes is invalidated. EVID-049 is correctly rejected as stale rather than reused.

3. **PASS — C4, affected files, tests, consequences, and rollback are aligned.** C4 L2 now labels snapshot-v1 plus events-v1 on the canonical store/output edge and explains the embedded-schema flow. Affected Files includes both production and fixture schema copies, CandidateIdentity construction/digests, manifests, pending-containing fixtures, and mirrored tests. Test 6 asserts both schema outputs and the complete cascade. Consequences name both incompatible schema changes. Rollback restores both schema copies, all affected fixtures/manifests and the CandidateIdentity tuple before rerunning goldens and wheel parity.

4. **PASS — D1 remains the minimal deterministic parent-removal repair.** Captured signed-Q16 `child_vel_x_q` is immutable, required, and sufficient for one next-tick attempt after projectile removal or phase-8 culling. Bombs inherit the moved Bomber's exact signed horizontal velocity; Parachutists carry explicit zero horizontally and configured vertical velocity. Phase 3 performs no parent lookup or fallback. Sorting, cap precedence, one attempt, zero RNG, non-snapshot event vocabulary, and parent-Spent behavior remain unchanged and testable in both directions and denial paths.

5. **PASS — D3 remains safely owned and fully testable.** Production uses exact `67108864` with no CLI/config/environment override. `input_trace.py` owns the constant/raw-size-first LF-index rule; `cli.py` owns bounded `L+1` reading, dispatch, error mapping, and exit. Exact-L/L+1, invalid data after the boundary, sparse/known-oversize input, no-output precedence, and negative public-override tests close the implementation seam without changing trace-v1.

6. **PASS — scope is disciplined.** No production module, public option, config field, protocol version, dependency, service, persistence, or user-data migration is added. The only intentional public-byte effects are the internal canonical pending field and its required schema/snapshot-derived artifact cascade; config, trace, help, and non-snapshot event vocabulary remain unchanged.

## Residual Risks and Gates

- A fresh non-coder oracle must still produce the exact amended generator and dual-schema/fixture/manifest bytes for this revision.
- ADR-002 is still draft and conflicts with active RFC-003 until guarded activation establishes it as the controlling refinement or a successor RFC incorporates it.
- Candidate implementation and empirical behavior remain subject to independent audit/Prove; this artifact review does not certify code.

## Interpretation

This draft Evidence informs ADR-002 only. It is not Evidence activation, Guardian approval, methodology completion, ADR activation, pipeline movement, Build authorization, source/test permission, candidate certification, or release approval. Any ADR body revision makes this review stale.

## Congruence Level Justification

`congruence_level: 3` is warranted because the reviewer directly inspected the exact repaired ADR revision, active governing PRD/RFC, prior blocker, stale oracle status, and every named generator/schema/identity/manifest/fixture/test/C4/rollback dependency in the same project context. The PASS is revision-bound and independently falsifiable.



