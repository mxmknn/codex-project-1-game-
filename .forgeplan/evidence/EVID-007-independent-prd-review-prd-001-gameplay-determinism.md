---
depth: tactical
id: EVID-007
kind: evidence
links:
- target: PRD-001
  relation: informs
status: draft
title: Independent PRD review — PRD-001 gameplay determinism
---

# Independent PRD review — PRD-001 gameplay determinism

## Structured Fields

evidence_type: audit
verdict: contradicts
congruence_level: 3
confidence: 0.96
parent_id: PRD-001

## Review Metadata

reviewer_identity: prd-reviewer/gameplay-20260802-a
reviewer_role: artifact-reviewer
generator_identity: forgeplan_creator/specification
reviewed_artifact_id: PRD-001
reviewed_artifact_updated_at: 2026-08-01T21:15:45.824794+00:00
review_verdict: CONCERNS

## Measurement

Fresh independent Role B review of canonical draft PRD-001 at the frozen revision above against active NOTE-001. The review challenged completeness, internal consistency, numerical balance plausibility, simulation state and collision determinism, scoring determinism, acceptance testability, cross-platform claims, accessibility and IP constraints, scope control, and traceability.

Observed ground truth:

- `forgeplan health` reported PRD-001 draft and NOTE-001 active.
- `forgeplan get PRD-001` returned updated_at exactly `2026-08-01T21:15:45.824794+00:00`, depth `standard`, and status `draft`.
- Direct canonical projection inspection confirmed the based_on NOTE-001 relation and the complete PRD sections, tables, requirements, acceptance scenarios, matrix, and traceability map reviewed here.
- `forgeplan get NOTE-001` confirmed the active parent Brief and its obligations for exact PRD collision/scoring rules, independent side thresholds, deterministic timing, platform matrix, accessibility, IP safety, and stability.

## Result

The PRD substantially resolves NOTE-001 and is tightly scoped, but it is not yet deterministic enough to activate as an implementation contract. Exact collision results depend on unspecified hitboxes and an unspecified whole-tick phase order. The stated cross-platform replay and compatibility acceptance surfaces are also broader than the pinned test matrix can prove. One default cooldown conflicts with the PRD tick-conversion wording. These are bounded specification repairs, so the verdict is CONCERNS rather than BLOCKER.

## Findings

1. CONCERN — Required collision geometry is absent. The PRD says collision geometry uses explicitly defined configurable rectangles or circles, yet gives no default dimensions or offsets for cannon, helicopter, parachutist body, canopy, bomber, or bomb, and gives no barrel length for projectile origin. It also does not state boundary inclusion for circle/rectangle contact. AC-03 through AC-08 therefore cannot construct canonical overlaps or distinguish a hit from a miss from this PRD alone. These defaults and contact semantics must be frozen before activation or explicitly delegated with testable constraints to an RFC; as written, the claim that collision outcomes are complete is false.

2. CONCERN — Projectile target priority does not define the complete per-tick state machine. The document specifies projectile ordering and target priority, plus terminal-cause priority, but omits the order among input, movement, spawning or release, projectile collisions, bomb-to-cannon collision, ground crossing, culling, scoring, and terminal freeze. A bomb simultaneously overlapping a projectile and cannon can either be destroyed safely or cause BOMB depending on phase order; a body can similarly be hit on the tick it crosses ground. AC-08 preserves score and count effects but does not resolve those survival/state conflicts. A total tick-phase order and removal/transition visibility rules are required for deterministic logs and scoring.

3. CONCERN — The cooldown default contradicts the timing normalization statement. At 120 Hz, 0.18 seconds equals 21.6 ticks, not an exact integer. Nearest-integer conversion makes it 22 ticks, approximately 0.183333 seconds, while AC-01 calls for a 0.18-second cooldown and the timing section says listed defaults are exact multiples where relevant. Specify the canonical integer tick value and acceptance tolerance, or choose an exact multiple.

4. CONCERN — The cross-platform claim is overbroad and numerically underspecified. NFR-003 and AC-10 demand byte-equivalent normalized gameplay events across x86_64 and arm64, but the PRD does not define numeric representation or quantization, collision epsilon/boundaries, canonical serialization/schema, or allowed handling of floating-point differences. The OS baselines also say Windows 11 23H2 or newer and macOS 14 or newer, which are open-ended sets, while the matrix tests only Pygame 2.6.1 despite declaring all versions >=2.6.0,<2.7 supported. Pin acceptance versions/builds and define normalization and numeric semantics, or narrow the guarantee to tested baselines.

5. CONCERN — Several acceptance claims lack a repeatable test protocol. Threat-free interval in H2 is undefined as to which entity states count as a threat and whether cap denials or terminal sessions are excluded. SC-02 does not define participant eligibility, standardized instructions, or when its two timers start. AC-12 combines visible cues, contrast, flash rate, silhouette discrimination, audio independence, and prohibited-material review without defining inspection artifacts or pass rules for silhouette and IP similarity. Split these into objective checks and a named manual-review protocol.

6. CONCERN — IP language is partly non-verifiable and partly tensions with mandated composition. The product necessarily places a cannon at bottom center and aircraft above, while the IP section categorically forbids imitating screen composition. Replace that broad prohibition with reviewable exclusions for identifiable expression and document the provenance/license check for every shipped font and optional sound. Repository string scans can support the naming rule but cannot establish non-imitation alone.

7. Residual balance risk — The selected pressure curve is arithmetically plausible but not evidenced as conservative. At L0, mean helicopter interval 3.6 seconds and drop probability 0.55 imply roughly one parachutist every 6.5 seconds before removals; at L5, the corresponding mean is roughly 2.6 seconds. With an independent side threshold of 6 and no landed persistence, session duration and fairness depend heavily on hitboxes, drop positions, and collision tuning that are currently unspecified. This does not block drafting, but defaults should be justified by seeded simulation or playtest evidence before they are treated as acceptance-locked balance.

8. PASS — Scope and traceability are otherwise strong. The PRD preserves every NOTE-001 gameplay entity and both loss classes, resolves the destroyed-canopy and x=400 side rules, excludes walking/pyramids and expansion features, uses a neutral product name and original-assets policy, and maps each parent obligation to FR/NFR/AC coverage. Score deltas are non-negative and the projectile target ordering is locally deterministic once missing geometry and tick phases are supplied.

## Interpretation

PRD-001 should remain draft. The concerns are concrete and remediable in the PRD without expanding MVP scope: define collision geometry and a total tick-phase order, make timing values tick-exact, narrow and formalize portability guarantees, and make subjective acceptance protocols auditable. This Evidence does not modify or activate PRD-001 and does not authorize implementation.

## Congruence Level Justification

Congruence level 3 is warranted because this review directly inspected the exact canonical PRD-001 revision and its active NOTE-001 parent in the same repository and assessed the requested activation-readiness dimensions against their stated requirements.

## Related Artifacts

| Artifact | Relation |
|----------|----------|
| PRD-001 | informs |

