---
depth: tactical
id: EVID-010
kind: evidence
links:
- target: PRD-001
  relation: informs
status: draft
title: Fresh Role B FPF ADI — PRD-001 final activation readiness
---

# EVID-010: Fresh Role B FPF ADI — PRD-001 final activation readiness

## Structured Fields

evidence_type: audit
verdict: supports
congruence_level: 3
confidence: 0.99
parent_id: PRD-001

## Evidence Identity

evidence_gatherer_identity: forgeplan_evidence_gatherer/role-b/prd-001-final-20260802
evidence_gatherer_role: independent-fpf-adi-role-b
target_generator_identity: forgeplan_creator/prd_resolver
target_artifact_id: PRD-001
target_artifact_status: draft
target_updated_at: 2026-08-01T21:37:14.388635+00:00
adi_verdict: PASS
selected_hypothesis: H1 — the frozen PRD revision is specification-complete and ready for guarded activation review

## Measurement

Fresh independent FPF ADI activation-readiness analysis of the canonical draft PRD-001 at exactly `2026-08-01T21:37:14.388635+00:00`. The analysis inspected the canonical target returned by `forgeplan get PRD-001`, active parent NOTE-001, the Evidence template instantiated for this record, prior draft concerns only as falsification prompts, repository lifecycle state, target-only schema validation, and the deterministic methodology report. Earlier Evidence conclusions were not adopted as premises.

The decision tested is whether the frozen PRD is now a closed Standard-depth product contract that can proceed to independent review and Guardian gating without downstream invention, fabricated empirical evidence, or lifecycle bypass.

## Abduction

### Hypothesis 1 — The frozen PRD revision is specification-complete and ready for guarded activation review

Falsification test: find any unresolved collision boundary, same-tick precedence, cooldown interpretation, gameplay numeric representation, random sample mapping, aircraft spawn coordinate, serialization ambiguity, compatibility overclaim, unrepeatable human-review protocol, or empirical prerequisite that cannot be satisfied in the guarded lifecycle.

Evidence:

- Collision geometry is normative for all seven gameplay components. Rectangle edges and circle circumferences are inclusive; rectangle/rectangle, circle/circle, and circle/rectangle tests are defined in Q units with no epsilon; canopy/body overlap priority and immediate removal are explicit.
- The ten-phase tick pipeline totally orders input, timing, spawn/release, movement and state transitions, projectile collisions, bomb/cannon contact, ground crossings, commit/culling, terminal selection, and canonical logging. Same-tick visibility and the BOMB > LEFT_OVERRUN > RIGHT_OVERRUN terminal order are explicit.
- Fire eligibility is exactly tick-based: a shot on tick `t` rejects attempts through `t+21` and permits the next shot at `t+22`; the canonical value is 22 ticks, exactly 11/60 second, with no tolerance.
- Gameplay state uses signed Q16 integers and a checked-in Q1.30 direction table. Configuration and event output have fixed bytes, digests, key order, integer-only gameplay values, LF-only JSONL, no BOM, deterministic payload/live-entity ordering, and no platform-dependent string escaping.
- Compatibility is claimed only for exact passing M1–M3 manifest records. Each record fixes OS/build, architecture, CPython 3.12.10, Pygame 2.6.1, SDL/linked libraries, display backend, lock/build/configuration/table/schema digests, PRNG identifier, timestamp, and Evidence ID; all unmanifested variants are explicitly best-effort.
- Learnability, accessibility, silhouette identification, and IOEPR protocols state eligibility, fixed stimuli/script, timer anchors, thresholds, raw records/digests, independent identities, rerun rules, and exact candidate binding. Objective checks do not substitute for the named human expression review.
- Candidate balance is exact before activation but explicitly analytically supported rather than empirically certified. The 100-seed simulation and five-person protocol are now a mandatory post-implementation Prove gate before acceptance/release, so guarded PRD -> RFC -> Build ordering can produce the candidate they require.
- The sole gameplay PRNG is fully specified PCG XSH RR 64/32 fixed-sequence with exact initialization, modulo arithmetic, output transform, unbiased rejection sampling, inclusive-range transform, endpoint-to-tick conversion, entity-specific sample order, Bernoulli mapping, and zero-consumption capacity-denial behavior.
- Aircraft spawn centers are exact: helicopter LTR `-2097153` Q and RTL `54525952` Q; bomber LTR `-2359297` Q and RTL `54788096` Q. The stated half-extents yield source-side inclusive bounds of `-1` Q or `52428800` Q, removing the earlier one-Q implementation choice.

Deduction: no tested concern leaves material product behavior or lifecycle evidence timing to downstream invention. H1 survives.

### Hypothesis 2 — Determinism remains underdefined despite the added PCG and fixed-point wording

Falsification test: trace one admitted helicopter spawn, one denied spawn, and one replay record from seed initialization through raw draws, bounded transforms, state updates, coordinates, event ordering, and terminal snapshot, and identify an unbound implementation choice that can change canonical bytes.

Evidence:

- Initialization fixes both discarded transitions and session-seed addition modulo 2^64. `next_u32` fixes old/new state use, multiplier, increment, shifts, rotation, masks, and 32-bit return.
- Bounded sampling fixes the rejection threshold, consumes every rejected draw, and defines inclusive ranges without floating point. Decimal interval endpoints are exact base-10 rationals converted independently by round-half-away-from-zero.
- A successful helicopter consumes next interval, direction, lane, drop x, and drop decision in that order; a bomber consumes next interval then direction. Initial deadlines, bomb release, rendering, diagnostics, and effects consume no gameplay RNG. Capacity denials consume no raw draw and retry scheduled aircraft after 60 ticks.
- Q16/Q1.30 arithmetic, exact aircraft Q coordinates, deterministic creation sequences, total phase order, canonical envelope/key ordering, sorted payload/live entities, LF bytes, and manifest/table/schema/configuration digests bind the replay surface.

Deduction: the proposed ambiguity does not survive the trace. The PRD defines all random and gameplay-state choices required to reproduce the canonical stream; implementation must supply test vectors, but does not choose semantics. H2 is falsified.

### Hypothesis 3 — The acceptance protocols or compatibility claim are still non-repeatable

Falsification test: attempt to repeat the learnability, accessibility, silhouette, provenance, and cross-platform checks and look for an unspecified population, stimulus, clock start, threshold, environment identity, evidence record, or candidate identity that permits incompatible pass decisions.

Evidence:

- The five-person learnability protocol fixes participant eligibility, the moderator script, first-render timing anchors, the three required facts, named-target condition, one-run/no-rehearsal rule, 4-of-5 threshold, per-person records, candidate digest tuple, manifest, and raw-result digest.
- AC-12A fixes inventory, glyph-size, contrast, audio-disabled, and rolling flash checks with numeric pass thresholds. AC-12B fixes grayscale/hue-equalized stills, three-second clips, hidden labels/HUD, complete class list, five eligible participants, all-class pass rule, hashed stimuli, randomized order, responses, and full rerun on failure.
- AC-12C requires a named implementer-independent IOEPR, release-tree and manifest inspection, zero prohibited strings/materials, provenance for every graphic, complete font/sound licensing, a signed expression checklist, and objective scan/hash attachments that do not replace human judgment.
- M1–M3 are exact environment records rather than version ranges, and support exists only after the exact record passes. Candidate-changing digest differences invalidate carried-forward empirical Evidence.

Deduction: the protocols define repeatable procedures and attributable pass criteria while correctly reserving subjective expression judgment for an independent named reviewer. H3 is falsified.

### Hypothesis 4 — The balance gate is still cyclic or analytically incoherent

Falsification test: show either that PRD activation still requires an executable/playable result before guarded Build, or that the frozen candidate fails its own endpoint arithmetic, monotonic-pressure, cap, or invariant checks.

Evidence:

- The PRD now states that no executable simulation, rendered playtest, or empirical balance result is prerequisite to PRD activation or RFC readiness. Pre-activation support is limited to analytical candidate justification.
- Helicopter L0 endpoints convert to `[384,480]` ticks with mean `432/120 = 3.6` seconds; L5 converts to `[204,300]` with mean `252/120 = 2.1` seconds. Drop numerators rise from 11/20 to 16/20, so expected offered-drop spacing moves from approximately `3.6/0.55 = 6.545` seconds to `2.1/0.80 = 2.625` seconds, approximately 2.49x pressure.
- Bomber L0 `[2880,3600]` has mean 27 seconds; L5 `[1200,1920]` has mean 13 seconds, approximately 2.08x pressure. Every listed helicopter and bomber interval decreases monotonically by level while speeds and drop probability rise monotonically.
- Global and subtype caps, denial counters, deterministic retries, cleanup, censored-run semantics, and exact phase-10 threat membership bound the analytical invariants without claiming empirical fairness.
- After guarded Build, one immutable build/configuration/direction-table/event-schema digest tuple must pass both the disclosed 100-seed suite and five-person protocol before acceptance/release. Failure requires complete-table PRD/RFC revision, a new candidate, and full rerun; silent tuning, seed substitution, and evidence carry-forward are prohibited.

Deduction: the previous lifecycle cycle is removed and the pre-activation arithmetic is internally coherent. Empirical fairness appropriately remains an open Prove question, not an unresolved activation prerequisite. H4 is falsified.

## Deduction

The exact frozen revision resolves every prior activation-readiness concern tested here. Geometry plus the phase pipeline determine contact and same-tick outcomes; tick-exact cooldown and integer arithmetic eliminate frame/float discretion; PCG and sampling rules close random-sequence choices; exact aircraft Q coordinates close spawn-boundary choices; canonical bytes and exact manifests scope replay compatibility; and the human/accessibility/IP protocols are repeatable and attributable. The balance gate is feasible because specification support precedes activation while empirical candidate proof follows guarded Build and still blocks acceptance/release.

No statement in this Evidence certifies implemented balance, performance, accessibility, art originality, or cross-platform replay. Those remain future candidate-bound Prove obligations exactly as the PRD requires.

## Induction

### Selected Hypothesis

H1 is selected: the canonical PRD-001 revision at `2026-08-01T21:37:14.388635+00:00` is specification-complete and supports proceeding to the separate independent review, methodology, Guardian, and guarded activation gates.

Exact target revision: `PRD-001 updated_at = 2026-08-01T21:37:14.388635+00:00`.

Identity: `forgeplan_evidence_gatherer/role-b/prd-001-final-20260802`, independent of target generator `forgeplan_creator/prd_resolver`.

## Result

PASS / supports. No unresolved issue was found in the requested collision geometry, total tick order, tick-exact cooldown, fixed-point/canonical logs, exact manifested compatibility, learnability/accessibility/IP protocols, lifecycle-feasible balance gate, PCG/sampling semantics, or aircraft spawn Q coordinates. PRD-001 may proceed to the remaining separate gates if its canonical revision remains exact.

## Trade-offs

- Exact PCG, Q arithmetic, serialization, spawn coordinates, and manifest identity reduce implementation freedom, but make replay failures attributable and acceptance falsifiable.
- Exact environment records narrow the support claim, but avoid promising portability for untested patch/library/display combinations.
- Moving empirical balance and learnability proof to post-implementation Prove accepts candidate uncertainty at PRD activation, but preserves a hard pre-release block, immutable candidate binding, full-rerun discipline, and controlled PRD/RFC revision on failure.
- Human protocols cost five eligible participants and independent reviewers, but prevent automated metrics from falsely certifying learnability, recognizable silhouettes, or original expression.

## Interpretation

This tactical Evidence informs PRD-001 only. It is not a Guardian decision, target activation, score mutation, phase transition, implementation authorization, or empirical release certification. The target and this Evidence remain draft pending separate guarded actions.

## Congruence Level Justification

congruence_level 3 is justified because the evidence-gatherer directly inspected the exact canonical target revision, its active Brief parent, its normative rules and acceptance protocols, repository lifecycle constraints, canonical validation output, and precise arithmetic/coordinate consequences in the same project context.

