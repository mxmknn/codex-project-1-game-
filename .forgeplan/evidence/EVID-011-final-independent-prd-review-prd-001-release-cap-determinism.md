---
depth: tactical
id: EVID-011
kind: evidence
last_modified_at: 2026-08-01T21:41:32.578296+00:00
last_modified_by: codex-mcp-client/0.146.0-alpha.9.2
links:
- target: PRD-001
  relation: informs
status: draft
title: Final independent PRD review — PRD-001 release-cap determinism
---

# Final independent PRD review — PRD-001 release-cap determinism

## Structured Fields

evidence_type: audit
verdict: contradicts
congruence_level: 3
confidence: 0.99
parent_id: PRD-001

## Review Metadata

reviewer_identity: prd-reviewer/gameplay-20260802-c
reviewer_role: artifact-reviewer
generator_identity: forgeplan_creator/prd_resolver_final
reviewed_artifact_id: PRD-001
reviewed_artifact_updated_at: 2026-08-01T21:37:14.388635+00:00
review_verdict: CONCERNS

## Measurement

Fresh independent Role B review of canonical draft PRD-001 at the frozen revision above against active NOTE-001 and the prior draft EVID-007, EVID-008, and EVID-009 concerns. The review challenged parent traceability, scope, collision and scoring determinism, whole-tick visibility, fixed-point and cross-platform claims, acceptance repeatability, original-expression controls, balance-gate lifecycle feasibility, exact PRNG/sampling behavior, aircraft spawn coordinates, cap-denial behavior, and downstream RFC/build discretion.

Observed ground truth:

- `forgeplan health` reported PRD-001 draft, NOTE-001 active, no stale Evidence, and project-level attention items unrelated to this target review.
- `forgeplan get PRD-001` returned status `draft`, depth `standard`, and `updated_at` exactly `2026-08-01T21:37:14.388635+00:00`.
- `forgeplan get NOTE-001` returned the active Standard parent Brief.
- `forgeplan get EVID-007`, `EVID-008`, and `EVID-009` returned the earlier frozen-review concerns; all remain draft and were treated as review inputs, not qualifying active Evidence.
- The canonical PRD body at the frozen revision defines exact Q16 geometry, inclusive collision predicates, a ten-phase tick pipeline, 22-tick cooldown, exact PCG XSH RR transition and seed expansion, unbiased bounded and inclusive sampling, exact off-screen aircraft centers, exact M1–M3 claims, repeatable human-review protocols, and a post-implementation digest-bound Prove gate.

## Result

CONCERNS. The revision resolves every concern expressly recorded in EVID-007, EVID-008, and EVID-009 and is coherent with active NOTE-001. One bounded but gameplay-material ambiguity remains: the PRD specifies capacity denial for parachutist and bomb releases without specifying whether the parent aircraft consumes the release opportunity, retries, or—if it retries—the retry deadline and behavior after leaving the trigger position. Because conforming implementations can diverge in entity counts, threat pressure, terminal outcomes, cap telemetry, and canonical JSONL, PRD-001 is not yet free of hidden implementation discretion.

## Findings

1. PASS — NOTE-001 traceability and scope are coherent. PRD-001 preserves the fixed 800x600 keyboard loop, cannon, helicopters, parachutists, bombers, bombs, scoring, independent Left/Right overrun losses, bomb loss, immediate restart, increasing pressure, diagnostics, 200-entity ceiling, original-expression constraints, and desktop Python/Pygame intent. It resolves the Brief-authorized PRD decisions without adding walking, pyramids, networking, persistence, packaging, or other growth scope.

2. PASS — All six primary EVID-007 specification concerns are resolved. Normative entity hitboxes, projectile origin, inclusive contact rules, fixed-point arithmetic, and zero epsilon close collision geometry. The ten-phase pipeline and immediate-removal visibility close same-tick outcome ordering. The cooldown is exactly 22 ticks with eligibility at t+22. Canonical integer gameplay state, direction-table bytes, v1 JSONL rules, and exact manifested M1–M3 baselines narrow portability to a testable claim. Threat-free semantics, learnability timing, silhouette/accessibility protocols, and IOEPR artifacts make acceptance repeatable. The IP rules exempt unavoidable functional composition while requiring attributable original expression and complete font/sound provenance.

3. PASS — The EVID-008 lifecycle BLOCKER is resolved. Sections SC-02, SC-07, Spawn Cadence and Difficulty Curve, AC-13, Dependencies, Observability, Rollout, traceability, and Unresolved Assumptions consistently place the executable 100-seed simulation and five-person playtest after guarded implementation and before MVP acceptance/release. Pre-activation support is explicitly analytical only. Failure invalidates the candidate, blocks release, requires controlled complete-table PRD/RFC revision and a new digest tuple, and forces full reruns without silent tuning.

4. PASS — The EVID-009 deterministic gaps are resolved. The sole gameplay generator is specified by exact PCG state transition, constants, seed expansion, modulo behavior, output rotation, and identifier. Rejection sampling, inclusive integer endpoints, exact decimal-to-tick conversion, direction/lane/drop/Bernoulli mappings, successful-spawn call order, capacity-denial zero-consumption, and session seed derivation are normative. Helicopter and bomber source-side center coordinates are exact Q-unit values for each direction. These rules remove library selection and off-screen placement discretion.

5. CONCERN — Child-release cap denial remains underdefined. The phase pipeline says denied creations “schedule the specified retry,” but the only specified retry is the 60-tick policy for scheduled helicopter and bomber spawns. The RNG section explicitly names capacity-denied parachutist and bomb releases and fixes their RNG consumption at zero, yet it does not say whether a helicopter whose successful drop decision reaches its sampled x, or a bomber that reaches/crosses its corridor, consumes its one release opportunity on denial, retries next tick, retries after 60 ticks, or retries only while still in the trigger region. This also conflicts with the bomber statement that it “releases exactly one bomb” when the cap can deny creation. Each policy conforms to parts of the current wording but produces different child counts, cap-denial series, threat gaps, collisions, scores, terminal times, and canonical event bytes. Before activation, specify one policy for each child type, including opportunity-consumption state, retry deadline/order, behavior after the trigger point or parent culling, and whether a later admitted retry changes RNG state (expected zero under the current contract). Add a cap-saturated acceptance scenario covering both child types.

6. PASS — Candidate balance is lifecycle-feasible without being falsely certified. Endpoint arithmetic is internally consistent: helicopter mean interval changes 3.6 to 2.1 seconds, expected pre-removal release spacing changes approximately 6.55 to 2.625 seconds as probability rises 0.55 to 0.80, and bomber mean interval changes 27 to 13 seconds. The PRD correctly treats these as analytical pressure checks, keeps fairness provisional, and requires independent digest-bound empirical Evidence only when a guarded implementation exists. Residual balance risk is explicit and appropriately blocks acceptance/release rather than PRD activation.

7. CONCERN — Activation readiness therefore needs one narrow specification repair and a fresh frozen-revision review. The concern does not require implementation, new scope, balance evidence, or lifecycle reordering; it requires completing the already-promised cap semantics so an RFC and implementation cannot choose different gameplay behavior.

## Interpretation

PRD-001 should remain draft at the reviewed revision. The prior review lineage is successfully resolved, but the child-release denial state machine must be made total before the PRD can serve as a no-discretion gameplay contract. This Evidence remains draft, informs PRD-001 only, does not activate or score any artifact, does not advance the pipeline, and does not authorize source, test, target, phase, or file changes.

## Congruence Level Justification

Congruence level 3 is warranted because the reviewer directly inspected the exact canonical PRD-001 revision, its active NOTE-001 parent, the three named prior draft Evidence records, and the governing lifecycle, and traced the remaining ambiguity through capacity, RNG, tick ordering, observability, deterministic replay, and acceptance outcomes.

## Related Artifacts

| Artifact | Relation |
|---|---|
| PRD-001 | informs |


