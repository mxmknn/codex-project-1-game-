---
depth: tactical
id: EVID-013
kind: evidence
links:
- target: PRD-001
  relation: informs
status: active
title: Final Role B FPF ADI — PRD-001 activation readiness revision 2026-08-01T21:48:32Z
---

# EVID-013: Final Role B FPF ADI — PRD-001 activation readiness

## Structured Fields

evidence_type: audit
verdict: supports
congruence_level: 3
confidence: 0.99
parent_id: PRD-001

## Evidence Identity

reviewer_identity: forgeplan_evidence_gatherer/role-b/prd-001-final-20260802-d
reviewer_role: independent Role B evidence-gatherer
generator_identity: forgeplan_creator/prd_cap_resolver
target_artifact_id: PRD-001
target_artifact_status: draft
target_artifact_depth: standard
target_updated_at: 2026-08-01T21:48:32.863675+00:00
review_verdict: PASS
review_scope: final activation readiness; prior issue closure; lifecycle-feasible post-build balance gate; exact PCG, sampling, spawn, and one-shot child-release semantics

## Measurement

Fresh independent FPF ADI review of canonical draft PRD-001 at exactly `updated_at = 2026-08-01T21:48:32.863675+00:00`. Ground truth was read directly from `forgeplan get PRD-001` and the canonical projection. The active ForgePlan operating contract, Role B evidence template, project health, active NOTE-001 relationship, and prior issue lineage EVID-006 through EVID-011 were inspected. Earlier draft Evidence was used only to enumerate challenge classes, not as qualifying support.

The review traced each material behavior through its normative definition, total tick phase, RNG consumption, cap outcome, canonical event/counter effect, acceptance scenario, verification obligation, and lifecycle gate. Exact checks included:

- `forgeplan get PRD-001`: draft, Standard, updated exactly `2026-08-01T21:48:32.863675+00:00`.
- Tick phases 2–4 and the release exception: triggers atomically spend the aircraft opportunity, create one immutable next-tick pending attempt at the stored center, and survive later parent removal/culling.
- RNG contract: PCG XSH RR 64/32 transition/initialization, modulo arithmetic, unbiased rejection sampling, inclusive ranges, endpoint conversion, admitted-spawn sample order, and zero-draw capacity denial.
- Cap contract and AC-09B: one denied child attempt creates no child, permanently consumes the opportunity, schedules no retry/deadline, increments exactly one precedence-selected cap counter, emits exactly one ordered `child_release_denied` event, and cannot revive when capacity later becomes free.
- Balance lifecycle: analytical candidate consistency supports PRD activation; guarded implementation precedes the digest-bound 100-seed and five-person Prove gate; that empirical gate blocks acceptance/release and requires full controlled revision/rebuild/rerun on failure.
- CLI `forgeplan reason PRD-001 --fpf` was unavailable because the configured API key was absent. Per the CLI fallback condition, this Role B record performs and documents the FPF Abduction–Deduction–Induction cycle directly and does not save an extra Note.

## Abduction — Competing Explanations

### Hypothesis 1 — The frozen revision is specification-complete for guarded PRD activation

Falsification test: identify any prior issue class or newly introduced cross-section contradiction that allows two conforming RFCs to produce different gameplay, canonical events, acceptance timing, or release decisions.

Evidence: geometry and collision predicates are exact; the ten-phase pipeline binds visibility and terminal order; fixed-point movement and the direction table bind numeric outcomes; PCG, bounded sampling, endpoint conversion, and per-entity sample order bind randomness; exact source-side spawn centers bind initial placement; canonical JSONL and exact M1–M3 manifest records scope replay claims; human/accessibility/original-expression protocols bind future acceptance; the balance gate is explicitly post-Build Prove; and the final one-shot denial state machine is repeated consistently in the entity rules, phases 3–4, cadence, RNG, diagnostics, AC-09B, verification, and traceability.

Deduction: no reviewed requirement leaves a gameplay-material choice to an RFC or implementation. H1 remains viable.

### Hypothesis 2 — The post-build balance gate is still lifecycle-infeasible or falsely certifies fairness before implementation

Falsification test: find a clause requiring executable simulation or participant results before PRD/RFC activation, or a route allowing an unproved candidate to be accepted or released.

Evidence: the candidate constants are exact before activation, but pre-activation support is expressly analytical only. Endpoint arithmetic is coherent: helicopter interval mean falls from 3.6 s to 2.1 s; successful-drop probability rises from 11/20 to 16/20; offered parachutist spacing correspondingly falls from about 6.55 s to 2.625 s; bomber interval mean falls from 27 s to 13 s. The PRD explicitly says no executable simulation, rendered playtest, or empirical balance result is prerequisite to PRD activation or RFC readiness. After guarded implementation, AC-13 requires one immutable build/configuration/direction-table/event-schema digest tuple to pass at least 100 disclosed seeds and the five-person protocol before acceptance/release. Any failure or tuple change blocks acceptance and forces controlled complete-table PRD/RFC revision, a rebuilt tuple, and full reruns with no silent tuning or seed substitution.

Deduction: specification activation and empirical product proof occur in feasible order, while uncertainty about actual balance remains a hard later gate rather than a premature claim. H2 is falsified.

### Hypothesis 3 — PCG, sampling, or scheduled spawning still permits divergent deterministic traces

Falsification test: trace initialization, raw output, bounded rejection, interval conversion, admitted spawns, capacity-denied spawns, and session restart, looking for an unspecified draw, mapping, deadline, or platform-dependent numeric operation.

Evidence: state initialization, multiplier, increment, old/new-state use, shifts, rotation, masks, and modulo-2^64 behavior are exact. Bounded sampling fixes `threshold=(2^32-n) mod n`, consumes every rejected raw draw, and returns the first accepted value modulo `n`; inclusive ranges and base-10 endpoint-to-tick rounding are exact and integer-only. An admitted helicopter consumes next interval, direction, lane, drop x, and Bernoulli in that order; an admitted bomber consumes next interval then direction. Initial deadlines and level-boundary visibility are exact. A capacity-denied aircraft spawn consumes no draw, retains its due request, and retries exactly 60 ticks later; a later admitted success consumes the full sequence. Session seeds and restart expansion are fixed.

Deduction: the random stream, sampled attributes, deadlines, and canonical trace are bound without library or floating-point discretion. H3 is falsified.

### Hypothesis 4 — One-shot child-release cap denial remains ambiguous in denial, retry, logging, RNG, or parent behavior

Falsification test: construct subtype-cap and global-cap saturation traces for both a successful helicopter opportunity and a bomber corridor trigger, then seek two permitted outcomes after the next-tick attempt, later free capacity, trigger exit, parent destruction, or parent culling.

Evidence: phase 4 atomically marks the opportunity triggered/spent and stores one immutable record at the trigger center. That record survives later parent removal/culling and yields exactly one phase-3 attempt next tick. Admission creates one child; denial creates none and permanently spends the opportunity. Only scheduled aircraft spawns use the 60-tick retry; child denial creates no retry or deadline. Denial consumes no new PCG output, including no later draw if capacity becomes free. The still-live parent continues ordinary movement, collision, and culling; a removed parent stays removed, while the already-created pending record still attempts once. Exactly one `child_release_denied` event records reason, parent, child type, and attempt tick; exactly one matching global-or-subtype counter increments with global precedence; no release-success, spawn-denial, or retry event is emitted for the failed child. AC-09B tests both child types, both cap classes, later free capacity, continued parent motion, and later culling.

Deduction: every challenged branch has one outcome and one observable trace. The prior EVID-011 concern is resolved. H4 is falsified.

## Deduction

The frozen revision closes all previously recorded issue classes without introducing a lifecycle cycle or a second child-release policy. The same semantics recur consistently at product-rule, pipeline, RNG, diagnostics, acceptance, and verification layers. In particular, “one release” means one triggered opportunity and exactly one next-tick creation attempt, not guaranteed child existence; capacity denial is terminal for that opportunity and has exactly defined state, RNG, counter, event, retry, and parent consequences.

This analysis does not certify implemented balance, performance, accessibility, original expression, or cross-platform replay. Those remain candidate-bound post-implementation Prove obligations.

## Induction

### Selected Hypothesis

H1 is selected. Canonical PRD-001 at exact `updated_at = 2026-08-01T21:48:32.863675+00:00` is internally coherent and specification-complete for the remaining independent methodology, Guardian, and guarded activation gates.

The selected explanation is supported because every adversarial alternative was tested against directly applicable normative clauses and produced no unresolved divergence. Revision identity and reviewer independence are exact:

- target generator: `forgeplan_creator/prd_cap_resolver`
- Role B reviewer: `forgeplan_evidence_gatherer/role-b/prd-001-final-20260802-d`
- target: `PRD-001`
- target revision: `2026-08-01T21:48:32.863675+00:00`

## Result

PASS / supports with confidence `0.99`. No unresolved issue remains in the reviewed activation-readiness scope. PRD-001 may proceed only to its separate methodology-coverage, active-independent-Evidence, Guardian, explicit-approval, and guarded activation gates if the canonical target revision remains unchanged.

## Falsification Summary

- Lifecycle-feasible balance gate: no pre-Build empirical prerequisite and no release bypass found.
- PCG/sampling/spawn semantics: no unspecified draw, mapping, conversion, deadline, or denial consumption found.
- One-shot child release: no alternative denial, retry, logging, RNG, stored-position, or parent-survival behavior found.
- Earlier collision, ordering, numeric, replay, compatibility, accessibility, learnability, and original-expression issue classes remain resolved at this revision.
- Any change to PRD-001 `updated_at` makes this frozen-review result stale and requires fresh evidence.

## Trade-offs

- Exact PCG, Q arithmetic, event serialization, and release-denial rules constrain implementation choices, but make divergence reproducible and attributable.
- One-shot denial can suppress a child because of transient saturation, but bounded entity count and deterministic non-retry behavior outweigh adaptive release pressure for this MVP; telemetry exposes every denial.
- Deferring empirical balance and learnability proof accepts product uncertainty at PRD activation, but preserves lifecycle feasibility and a hard digest-bound pre-release gate with full-rerun discipline.
- Exact environment manifests narrow portability claims, but prevent untested platforms or patch levels from inheriting unsupported replay guarantees.
- Human protocols and independent review add cost, but avoid treating automated checks as proof of learnability, silhouette recognition, or original expression.

## Interpretation

This tactical draft Evidence informs PRD-001 only. It is not a Guardian verdict, evidence activation, target activation, methodology score, phase transition, implementation authorization, or release certification. It authorizes no source, test, target, phase, or unrelated file mutation.

## Congruence Level Justification

`congruence_level: 3` is justified because the reviewer directly inspected the exact canonical target revision, its repository-local lifecycle contract and Role B template, the active parent relationship, prior issue lineage, and every normative clause relevant to the challenged outcomes in the same project context.

## Related Artifacts

| Artifact | Relation |
|---|---|
| PRD-001 | informs |



