---
depth: tactical
id: EVID-048
kind: evidence
links:
- target: ADR-002
  relation: informs
status: draft
title: Independent BMAD architecture review — ADR-002 divergence closure
---

# EVID-048: Independent BMAD/Architecture Review — ADR-002 Divergence Closure

## Structured Fields

evidence_type: audit
verdict: contradicts
congruence_level: 3
confidence: 0.995
parent_id: ADR-002

## Review Metadata

reviewer_role: bmad-architecture-reviewer
reviewer_identity: adr-reviewer/bmad-architecture-20260803-a
generator_identity: forgeplan_creator/adr002-divergence-author
review_verdict: BLOCKER
reviewed_artifact_id: ADR-002
reviewed_artifact_updated_at: 2026-08-03T19:45:55.151410+00:00
reviewed_artifact_status: draft
reviewed_artifact_projection_sha256: 2d1188b966d6ad01bb6c1982bdca3afbd0ee92d09b6fab429fdd6dd58759fd95
parent_prd_id: PRD-001
parent_prd_status: active
parent_prd_projection_sha256: ac84fa831fdf5d389477657c3faaedd9ae6305c08e571e6428d7e67100a9e86f
parent_rfc_id: RFC-003
parent_rfc_status: active
parent_rfc_projection_sha256: 33a7d361a2565e51d6b6341230bfc6f12e3c6efc419363997901587ca279fbe3

## Measurement

Independent Role B BMAD/architecture review of frozen draft ADR-002 revision `2026-08-03T19:45:55.151410+00:00` against active PRD-001, active RFC-003, and the current Wave-2 source/tests/resources. The reviewer did not author ADR-002 or the implementation and is distinct from the Role D generator and future coder/verifier.

Ground truth and checks:

- Read AGENTS.md, the complete forgeplan-audit instructions, the full ADR-002, active PRD-001/RFC-003 clauses, and current `model.py`, `simulation.py`, `events.py`, `input_trace.py`, `cli.py`, snapshot/event schemas, manifests, and relevant tests.
- `forgeplan get ADR-002` returned draft/standard at the exact frozen revision. `forgeplan validate ADR-002 --json` returned PASS with 0 errors and 0 warnings.
- Current `PendingRelease` lacks velocity; phase 3 looks up a live Bomber and falls back to zero; phase 4 records only parent/kind/position/tick. This reproduces the D1 gap against PRD-001 when the parent is removed after trigger.
- Current `input_trace.py` owns `DEFAULT_MAXIMUM_BYTES = 64 * 1024 * 1024` and applies the correct raw-byte/LF-index precedence. Current `cli.py` reads the whole trace with `Path.read_bytes()` before parsing, confirming the bounded `L+1` admission seam named by D3 is necessary.
- RFC-003 Appendix A constructs `snapshot`, passes that same schema object into `ev("snapshot", [0,10], snapshot)`, then builds `events-v1` from all branches. Direct decoding of the current `events-v1` resource confirms its snapshot branch embeds snapshot-v1 and its pending-release properties.
- No ADR/RFC/PRD/source/test/resource/pipeline mutation or activation was performed. The only intended mutations are this new draft Evidence and its `informs` relation to ADR-002.

## Result

BLOCKER. D1 is a minimal and deterministic fix, and D3 safely freezes production trace admission without a public CLI/config surface. D2 is not complete: changing the pending-release schema necessarily changes both `snapshot-v1.json` and `events-v1.json`, because RFC-003 embeds the snapshot schema inside the event schema's `snapshot` branch. ADR-002 instead mandates regenerating snapshot-v1 only and explicitly claims event bytes do not change. This leaves exact schema digests, candidate identity, affected files, oracle re-freeze, rollback tuple, and evidence invalidation incomplete.

## Findings

1. **BLOCKER — D2 incorrectly treats snapshot-v1 as the only changed schema.** RFC-003 Appendix A assigns the amended `pending` object into `snapshot.properties.pending_releases.items`, then passes the complete `snapshot` schema into `ev("snapshot", [0,10], snapshot)`. Consequently, adding required `child_vel_x_q:I64` changes the canonical bytes and SHA-256 of both `schemas/snapshot-v1.json` and `schemas/events-v1.json`. ADR-002 says to regenerate snapshot-v1 only and says “event ... bytes do not change,” which is mechanically false. A candidate following that decision would ship an event schema whose embedded snapshot branch rejects the newly required pending object or would silently change an undeclared digest.

2. **BLOCKER cascade — re-freeze, identity, C4/affected files, and rollback are incomplete for the same root cause.** The repair must also regenerate packaged and oracle-copy `events-v1.json`; update the event-schema rows in fixture/release/candidate manifests; update `CandidateIdentity.event_schema_digest` and every diagnostic/run manifest binding it; refresh affected schema/golden/resource/wheel-parity tests; and invalidate evidence bound to the old event-schema digest. C4 L2's canonical-output/resource flow, `Affected Files`, Required Migration test 6, Consequences, and rollback tuple must explicitly include this second schema. Gameplay event streams containing snapshots with non-empty pending releases also change because their snapshot payload gains the field, even though `release_triggered` and non-snapshot event vocabulary remain unchanged.

3. **PASS — D1 fully resolves parent-removal Bomb inheritance with minimal state.** Capturing signed-Q16 `child_vel_x_q` atomically from the moved Bomber in phase 4 makes the next-tick phase-3 attempt independent of live-parent lookup, direction reconstruction, later difficulty, projectile removal, or phase-8 culling. `0` for Parachutists is explicit, immutable, and schema-required; Bomb admission uses the captured nonzero signed value in both travel directions. Sorting, cap precedence, one-shot semantics, zero RNG, parent-Spent behavior, and existing event order remain unchanged and are covered by concrete parent-live/removed/culled/denied tests.

4. **PASS — D3 ownership and precedence are safe and testable.** Exact `L=67108864`, a named stdlib parser constant, production CLI dispatch with no override, raw-size-first precedence, LF counting in the first L bytes, and bounded `L+1` reading select one cross-candidate result. The private injectable limit is appropriately test-only. Exact-L, L+1, invalid-byte-after-limit, sparse/declared-oversize, no-output, and public-grammar/config-negative tests are sufficient. Current unbounded `Path.read_bytes()` is an implementation gap explicitly in scope for `cli.py` or a bounded trace-read seam, not a reason to broaden public configuration.

5. **PASS — no unnecessary product surface or unrelated architecture change is introduced.** ADR-002 preserves the public CLI grammar, config-v1 bytes, trace-v1 format, event vocabulary, phase/RNG/cap order, module count, offline boundary, and interactive/headless separation. D1 affects only immutable core/snapshot publication; D3 affects only admission ownership. No new service, dependency, persistence, or user migration is proposed.

## Required Remediation

Revise D2 and every dependent section to state that both snapshot-v1 and events-v1 are incompatible pre-release re-freezes. Require exact independently derived byte lengths/digests for both schemas, both packaged/oracle copies, every referencing manifest and candidate identity field, all pending-containing gameplay snapshots, and affected tests/evidence. Preserve the valid D1 and D3 decisions unchanged. Freeze a new ADR-002 revision and obtain a fresh independent review.

## Interpretation

This draft Evidence informs ADR-002 only. It must not be treated as supporting PASS Evidence while `review_verdict: BLOCKER`. It is not activation, Guardian approval, pipeline movement, Build authorization, source/test permission, candidate certification, or release approval. Any ADR revision makes this review stale.

## Congruence Level Justification

`congruence_level: 3` is warranted because the review directly inspected the exact ADR revision, active governing PRD/RFC, current code and resources, and the exact RFC schema generator/dataflow that causes the blocker. The contradiction is deterministic and byte-observable, not speculative or implementation-defined.


