---
depth: tactical
id: EVID-009
kind: evidence
last_modified_at: 2026-08-01T21:30:30.825026+00:00
last_modified_by: codex-mcp-client/0.146.0-alpha.9.2
links:
- target: PRD-001
  relation: informs
status: draft
title: Fresh Role B FPF ADI — PRD-001 revised activation readiness
---

# Fresh Role B FPF ADI — PRD-001 revised activation readiness

## Structured Fields

evidence_type: audit
verdict: contradicts
congruence_level: 3
confidence: 0.99
parent_id: PRD-001

## Review Metadata

reviewer_identity: forgeplan_evidence_gatherer/role-b/prd-001-fresh-20260802
reviewer_role: independent Role B evidence-gatherer
target_artifact_id: PRD-001
target_artifact_status: draft
target_artifact_depth: standard
target_revision_updated_at: 2026-08-01T21:26:08.237830+00:00
review_verdict: CONCERNS
review_scope: activation readiness; geometry; ordered tick pipeline; fixed-point determinism; acceptance protocols; balance-evidence feasibility
independence: reviewer did not generate or edit PRD-001 and did not implement the product

## Measurement

Fresh independent FPF ADI of the canonical PRD-001 revision identified above. The review read the complete canonical projection and context, the active NOTE-001 parent relationship, the ForgePlan operating contract, and the repository inventory. The repository contains planning and governance artifacts but no runnable game, simulator, gameplay source, test harness, acceptance manifest, telemetry, stimuli, or playtest build. The provider-backed `forgeplan_reason` call was attempted without `--save` and reported that its LLM provider was unavailable; Role B therefore executed the ADI cycle independently and records the full hypotheses, falsification tests, evidence, and deductions below.

## Abduction

### Hypothesis

**H1 — The revised PRD is ready for activation exactly as written.**

Falsification test: find any normative behavior for which two conforming implementations can produce different gameplay bytes, or any required pre-activation evidence that cannot be generated under the guarded lifecycle and current repository state.

Evidence:

- Normative Q16 positions, Q1.30 direction lookup, inclusive collision predicates, hitbox dimensions, integer tick timing, 10-phase ordering, immediate-removal visibility, canonical JSONL, exact M1–M3 records, and AC-03 through AC-08 remove the major ambiguities found in the earlier revision.
- However, the PRD names only “one pseudorandom generator” and its call categories. It does not freeze the PRNG algorithm/state transition, integer/range sampling transformation, interval endpoint discretization, or Bernoulli threshold mapping. Two implementations can consume calls in the same order yet produce different directions, lanes, deadlines, drop decisions, and JSONL.
- “Center spawns just outside the source edge” does not specify the exact Q-unit x coordinate for a 64-pixel helicopter or 72-pixel bomber. Center x at one half-extent beyond the edge versus one additional Q unit beyond it both satisfy an ordinary reading of “outside” but alter entry timing, release timing, culling, and event bytes.
- The balance section requires independent 100-seed simulation and five-person playtest results before PRD activation, although no executable candidate exists and guarded source/test writes require an active downstream RFC.

Deduction: H1 is falsified. The revision is substantially stronger, but it is not a closed activation contract as written.

### Hypothesis

**H2 — The mandatory pre-activation 100-seed simulation and five-person playtest can be satisfied without implementation.**

Falsification test: identify an existing executable/reference simulator and playable build conforming to the exact geometry, tick pipeline, configuration, UI, and telemetry contract, or show a non-implementation method that can produce the required terminal times, side landings, threat gaps, bomb contacts, cap denials, level populations, intentional-hit observations, and first-render timing.

Evidence:

- Repository inventory contains only `AGENTS.md` outside hidden governance/project metadata; there is no game source, simulator, test harness, asset set, or runnable build.
- Analytical ratios in the PRD establish increasing offered pressure only. They cannot derive collision-dependent survival, bomb contacts, cap behavior, terminal-time distribution, player effectiveness, learnability, intentional hits, silhouette recognition, or rendered-frame timing.
- A new headless simulator implementing the canonical entity state machine would itself be implementation and test-source work. A five-person playtest necessarily requires a rendered playable candidate.
- The operating contract requires Brief(active) → PRD(active) → RFC(active) before Build and keeps source/test writes locked until RFC readiness and build unlock. PRD-001 additionally says its empirical evidence is required before PRD activation and before RFC/build readiness.

Deduction: H2 is falsified in the current state. The requirement is cyclic, not merely awaiting reviewer effort.

### Hypothesis

**H3 — Preserve the exact candidate defaults, activate only after bounded specification repair, and relocate empirical balance/playtest proof to a post-implementation release gate.**

Falsification test: show that moving empirical proof later permits silent tuning, releases unsupported balance, or weakens reversibility.

Evidence:

- The PRD already centralizes a complete candidate table, forbids implementation discretion, requires configuration digests, and states that balance is not locked without evidence.
- A bounded revision can freeze the PRNG/sampling algorithm and exact spawn Q coordinates before activation.
- The empirical gate can remain mandatory after an active RFC unlocks a candidate implementation and before MVP acceptance/release. Evidence can be tied to exact build revision, configuration/table digests, disclosed seeds, trace IDs, stimuli hashes, participants, and reviewer identity.
- Failed simulation or playtest results can require a controlled PRD revision to a new complete table plus rerun; they need not permit runtime tuning or acceptance of unsupported values.
- The source release has no persistent user data, so withdrawing a candidate and revising constants remains reversible.

Deduction: H3 is feasible and preserves governance intent while removing the lifecycle cycle.

### Hypothesis

**H4 — Use a throwaway pre-PRD prototype or informal manual calculation to satisfy the gate while leaving the wording unchanged.**

Falsification test: demonstrate that the artifact is independently reproducible, conforms to the exact target revision, is permitted by the source-write guard, and supports every required measurement.

Evidence:

- A throwaway simulator/playable prototype still implements the behavior whose build is gated, would lack an active RFC/readiness unlock, and would create an unattributed alternate implementation surface.
- Manual calculations cannot satisfy collision-, input-, rendering-, cap-, and participant-dependent measurements.
- Evidence not bound to the exact build/configuration/lookup-table bytes would not support the candidate specified by PRD-001.

Deduction: H4 is falsified. It evades rather than resolves the governance dependency.

## Deduction

The geometry and ordered tick pipeline are now coherent enough to derive same-tick canopy/body, bomb/projectile/cannon, landing, scoring, removal, and terminal-precedence outcomes. Fixed-point gameplay arithmetic and canonical serialization substantially support cross-platform replay. The remaining deterministic specification gaps are narrow but material: exact gameplay PRNG/sampling semantics and exact aircraft spawn x coordinates must be normative before an RFC implements them.

The test protocols are materially improved: learnability eligibility/timers, threat-free interval semantics, M1–M3 manifests, silhouette classification, accessibility thresholds, and provenance review are repeatable in principle. Their implementation-dependent portions cannot constitute evidence for a pre-implementation PRD gate.

The decisive contradiction is the balance evidence timing. PRD-001 requires results that only an implementation can emit while both the operating contract and the PRD prohibit reaching implementation until after PRD activation and RFC readiness. Current ForgePlan validation can report syntactic readiness, but it cannot make those empirical observations exist.

## Induction

### Selected Hypothesis

**H3 is selected.** PRD-001 should remain draft with a CONCERNS gate. Revise the PRD narrowly to:

1. name the exact PRNG algorithm/version or specify its complete integer state transition and seed expansion;
2. define exact range/interval/Bernoulli sampling transforms and endpoint rules without floating point;
3. state exact Q-unit helicopter and bomber spawn-center x coordinates for each direction;
4. replace “before PRD activation and therefore before RFC/build readiness” for 100-seed simulation and five-person playtest evidence with a mandatory post-implementation, pre-MVP-acceptance/release gate tied to an exact candidate revision and digests;
5. preserve the rule that failure triggers a controlled complete-table PRD revision and full evidence rerun, with no silent tuning.

After that target revision, obtain fresh independent Evidence and a fresh Guardian review before guarded activation.

## Result

CONCERNS. The revised PRD passes the reviewed geometry, collision-contact, phase-order, fixed-point representation, canonical-log, platform-matrix, and protocol-structure checks at the specification level. It does not pass activation readiness because deterministic RNG/spawn semantics remain underdefined and the mandatory pre-activation balance/playtest evidence is infeasible without implementation under the current guarded lifecycle.

This Evidence does not claim that the candidate balance is good or bad. It establishes that the required empirical proof cannot yet be produced and must not be fabricated or inferred from interval arithmetic.

## Falsification Summary

H1 was falsified by two remaining implementation-discretion points and the cyclic evidence gate. H2 was falsified by the absence of a conforming executable/simulator/build and by the lifecycle ordering. H4 was falsified because a throwaway prototype is still implementation and informal calculation cannot produce the required observations. H3 survived because it retains exact candidate values, attributable evidence, controlled revision on failure, and a hard release gate while permitting the necessary candidate to exist.

## Evidence and Deductions

- Exact target inspected: PRD-001 canonical `updated_at = 2026-08-01T21:26:08.237830+00:00`.
- Canonical context reports PRD-001 as draft, standard depth, validation passed, and linked to active NOTE-001.
- Repository inventory shows no runnable implementation or empirical balance/playtest records.
- Geometry and tick-pipeline repairs resolve earlier collision/order concerns.
- Integer gameplay state and canonical JSONL constrain arithmetic and serialization, but call order alone does not define random outcomes.
- Empirical simulation and human playtest measurements require a candidate implementation.
- Therefore activation should wait for the bounded wording/specification repairs above, not for impossible pre-implementation empirical results.

## Trade-offs

- Moving empirical proof to pre-release means the PRD activates with candidate rather than empirically locked balance. This is controlled by exact constants, no-tuning rules, digest-bound evidence, and mandatory revision/rerun on failure.
- Fully specifying a PRNG and sampling transforms adds specification detail but removes hidden library/runtime discretion and makes AC-10 meaningful.
- Exact off-screen spawn coordinates reduce implementation flexibility by a few Q units but eliminate divergent entry/release timing.
- Keeping the current gate blocks the lifecycle indefinitely; weakening or waiving the evidence would be worse than relocating it to the first stage where it is physically obtainable.

## Interpretation

This is tactical Evidence informing PRD-001 only. It is not a Guardian decision, score, activation, phase transition, implementation authorization, or balance certification. PRD-001 remains draft.

## Congruence Level Justification

congruence_level 3 is justified because Role B directly inspected the exact canonical target revision, its graph/context, the repository inventory, and the governing lifecycle, and evaluated the requested activation-readiness dimensions against the PRD’s own normative rules.

## Related Artifacts

| Artifact | Relation |
|---|---|
| PRD-001 | informs |


