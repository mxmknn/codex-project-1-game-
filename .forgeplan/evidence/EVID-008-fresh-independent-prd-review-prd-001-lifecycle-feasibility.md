---
depth: tactical
id: EVID-008
kind: evidence
links:
- target: PRD-001
  relation: informs
status: draft
title: Fresh independent PRD review — PRD-001 lifecycle feasibility
---

---
assigned_number: 8
created: 2026-08-01
id: EVID-008
kind: evidence
predicted_number: 8
slug: evid-fresh-independent-prd-review-prd-001-lifecycle-feasibility
status: draft
title: Fresh independent PRD review — PRD-001 lifecycle feasibility
updated: 2026-08-01
---

# Fresh independent PRD review — PRD-001 lifecycle feasibility

## Structured Fields

evidence_type: audit
verdict: contradicts
congruence_level: 3
confidence: 0.99
parent_id: PRD-001

## Review Metadata

reviewer_identity: prd-reviewer/gameplay-20260802-b
reviewer_role: artifact-reviewer
generator_identity: forgeplan_creator/prd_resolver
reviewed_artifact_id: PRD-001
reviewed_artifact_updated_at: 2026-08-01T21:26:08.237830+00:00
review_verdict: BLOCKER

## Measurement

Fresh independent Role B review of canonical draft PRD-001 at the frozen revision above against active NOTE-001 and the seven concern categories recorded in draft EVID-007. The review challenged internal consistency, acceptance feasibility, deterministic simulation semantics, compatibility scope, subjective-review protocols, original-expression constraints, balance evidence, traceability, and Standard-depth methodology readiness.

Observed ground truth and commands:

- `forgeplan health` reported PRD-001 draft, NOTE-001 active, and no active PRD-review Evidence.
- `forgeplan get PRD-001` returned status `draft`, depth `standard`, and updated_at exactly `2026-08-01T21:26:08.237830+00:00`.
- `forgeplan get NOTE-001` confirmed the active parent Brief and its obligations for exact gameplay rules, deterministic timing, accessibility, IP safety, compatibility, and stability.
- `forgeplan get EVID-007` supplied the seven prior concern categories and showed that Evidence remains draft against the earlier PRD revision.
- `python3 .codex/forgeplan-methodology-gate.py PRD-001 --mode methodology` returned S10=1/2, S11=1/2, S12=2/2, S13=2/2, C4=N/A, aggregate 6/8=75%, verdict BLOCKER. Its exact remediation is to activate an Evidence artifact containing three `### Hypothesis` sections and record one fresh active PASS reviewer Evidence with non-empty Findings.
- `.forgeplan/codex/pipeline.json` records Standard depth, phase `prd`, `dev_unlocked: false`, active Brief NOTE-001, and no PRD or RFC selected. `.codex/forgeplan-pipeline.py` permits Build unlock only after an active PRD advances the pipeline, an active based_on RFC advances it again, and `unlock-build` succeeds.

## Result

Six of the seven prior specification concerns are fully resolved at this frozen revision. The seventh, balance uncertainty, is acknowledged and supplied with an appropriate evidence design, but its mandatory placement before PRD activation is infeasible under the repository's fail-closed lifecycle. The PRD requires an executable canonical simulation and a five-person playtest before it may activate, while the pipeline forbids source/test writes until after PRD activation, RFC activation, readiness, and Build unlock. This circular dependency makes the current PRD impossible to satisfy as written. The verdict is therefore BLOCKER despite the otherwise strong revision.

## Findings

1. PASS — Prior concern 1, collision geometry, is resolved. The revised PRD normatively fixes the barrel length and projectile origin; cannon, projectile, helicopter, body, canopy, bomber, and bomb shapes/dimensions/offsets; inclusive rectangle and circle boundaries; fixed-point contact calculations; and zero epsilon. AC-03 through AC-08 can now construct canonical edge and overlap cases without downstream geometry discretion.

2. PASS — Prior concern 2, whole-tick ordering, is resolved. The ten-phase pipeline totally orders input, timing, spawn/release, movement/state changes, projectile collisions, bomb/cannon contact, ground crossings, commit/culling, terminal selection, and logging. It explicitly defines same-tick visibility and immediate removal, resolving the bomb/projectile/cannon and body/ground ambiguities identified in EVID-007.

3. PASS — Prior concern 3, cooldown inconsistency, is resolved. The cooldown is now canonically 22 ticks = 11/60 second, with eligibility at t+22 and no decimal tolerance. FR-003 and AC-01 use the same tick-exact rule.

4. PASS — Prior concern 4, numeric and portability overclaim, is resolved. Gameplay arithmetic is integer Q16 with canonical conversion and a checked-in integer direction table; collision boundaries and canonical v1 JSONL byte layout are specified. Compatibility is restricted to three exact manifested M1–M3 environment records, and unrepresented versions are explicitly best-effort rather than supported.

5. PASS — Prior concern 5, repeatability of acceptance protocols, is resolved. H2 defines threat membership, phase-10 interval boundaries, cap-denial treatment, censoring, and the 72,000-tick qualifying window. SC-02 now has eligibility, a fixed moderator script, timer anchors, pass thresholds, and required Evidence. AC-12 is split into objective accessibility checks, a blinded silhouette protocol, and a named independent original-expression/provenance review with recorded artifacts and pass rules.

6. PASS — Prior concern 6, IP language and composition tension, is resolved. The revised constraint exempts the unavoidable functional bottom-center-cannon/airborne-threat composition, prohibits identifiable non-functional derivation, and requires source/design history plus complete font/sound manifest and licensing review. AC-12C correctly treats scans and hashes as aids rather than proof of non-imitation.

7. BLOCKER — Prior concern 7, unsupported balance, is not lifecycle-resolved. Lineage from the concern to PRD sections is strong: the pressure arithmetic is marked provisional, R-01/R-06 identify fairness risk, and the proposed 100-seed telemetry plus five-person playtest would be persuasive post-implementation Evidence. But the PRD makes both mandatory before PRD activation and RFC/build readiness. A canonical 100-seed run requires executable simulation implementing the PRD's geometry, RNG, tick pipeline, and telemetry; the five-person protocol requires a rendered playable build. No such implementation exists, and the fail-closed pipeline has `dev_unlocked: false` until an active PRD and active RFC pass readiness. Analytical arithmetic cannot substitute for either named test. Thus the prerequisite depends on the state it prevents.

8. BLOCKER — The correct stage for the balance Evidence is Build/Prove after guarded Build unlock and before MVP/release acceptance, not before PRD activation. PRD activation should lock the candidate table and define the 100-seed and five-person acceptance protocols. An active RFC should design the simulator/telemetry and playable slice. After implementation, an independent evidence-gatherer should run the disclosed seeds and playtest; failure must block release and trigger controlled reopening/revision of PRD and RFC balance constants before another candidate. If the project wants an earlier check, only analytical range and invariant review is feasible before activation, and it must not be mislabeled as simulation or playtest Evidence.

9. CONCERN — Methodology coverage is structurally sound but not activation-ready. S12 and S13 are full, confirming the active based_on parent, informs wiring, schema validity, and lifecycle structure. S10 and S11 remain partial because qualifying independent Evidence is draft/incomplete or inactive. This new Evidence must remain draft under the reviewer contract and cannot self-satisfy the active-Evidence gate. Even after explicit approval and later activation, its BLOCKER verdict cannot serve as the fresh PASS required for PRD activation; the cyclic clause must first be corrected and a new frozen-revision PASS review performed.

10. PASS — Internal scope and NOTE-001 traceability are otherwise coherent. All parent gameplay entities and both loss classes are preserved, destroyed-canopy and x=400 rules are exact, expansion features stay out of scope, the neutral product name and independent-expression policy are retained, and FR/NFR/AC mappings cover the Brief obligations. No source implementation is authorized by this review.

## Interpretation

PRD-001 should remain draft at the reviewed revision. The necessary repair is narrow and governance-focused: move the mandatory executable 100-seed simulation and five-person playtest from the pre-PRD-activation gate to independent Build/Prove release evidence, while retaining the exact candidate constants and acceptance protocols in the PRD. A revised frozen PRD then requires fresh independent PASS Evidence, 100% applicable methodology coverage, and Guardian review before guarded activation. This Evidence does not activate or mutate PRD-001 and does not authorize implementation.

## Congruence Level Justification

Congruence level 3 is warranted because the review directly inspected the exact canonical PRD-001 revision, its active NOTE-001 parent, prior draft EVID-007, the deterministic methodology-gate output, and the repository's fail-closed pipeline implementation and state.

## Related Artifacts

| Artifact | Relation |
|----------|----------|
| PRD-001 | informs |

