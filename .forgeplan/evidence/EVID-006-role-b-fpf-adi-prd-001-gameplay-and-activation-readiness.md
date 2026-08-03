---
depth: tactical
id: EVID-006
kind: evidence
links:
- target: PRD-001
  relation: informs
status: draft
title: Role B FPF ADI — PRD-001 gameplay and activation readiness
---

# Role B FPF ADI — PRD-001 gameplay and activation readiness

## Structured Fields

evidence_type: fpf_adi
verdict: supports
congruence_level: 3
parent_id: PRD-001

## Review Metadata

evidence_gatherer_identity: forgeplan_evidence_gatherer/prd-adi-role-b-20260802
evidence_gatherer_role: Role B
analysis_mode: independent_manual_fpf_adi
forgeplan_reason_status: unavailable_missing_llm_configuration
reviewed_artifact_id: PRD-001
reviewed_artifact_updated_at: 2026-08-01T21:15:45.824794+00:00
scope: product_gameplay_requirements_and_prd_activation_readiness
selected_hypothesis: Hypothesis 1 — the deterministic bounded ruleset is ready to become the active product contract

This Evidence evaluates only canonical draft PRD-001 at exact revision 2026-08-01T21:15:45.824794+00:00. Role B inspected the artifact independently. The configured forgeplan reason command was attempted with FPF injection but could not run because the repository has no LLM provider block; this manual ADI preserves the required independent three-hypothesis analysis without changing configuration.

## Abduction — Competing Explanations

### Hypothesis 1 — The deterministic bounded ruleset is ready to become the active product contract

Evidence:

- Product intent is closed at the requirement level: one fixed-window keyboard session, four hostile threat classes, two independent loss classes, exact state transitions, immediate restart, scoring, visible feedback, and explicit exclusions.
- Gameplay ambiguity inherited from NOTE-001 is resolved through state-specific canopy outcomes, projectile and target ordering, centerline ownership at x=400, threshold timing, same-tick terminal precedence, and a complete positive-score matrix.
- The difficulty model is numerically bounded from L0 through L5, uses deadline-based schedules and a specified retry rule, and exposes telemetry capable of falsifying the tension hypothesis.
- Fixed 1/120-second ticks, integer timers, session-seed derivation, one gameplay RNG, a declared call order, tick-indexed replay input, and normalized event logging make determinism an acceptance property rather than an aspiration.
- FR-001 through FR-012 trace to user journeys, while AC-01 through AC-12 exercise the main states, collision outcomes, side accounting, difficulty, replay, capacity, accessibility, and IP constraints.
- Scope, dependencies, risks, observability, supported baselines, and rollback are explicit enough for an RFC to choose internal structure without renegotiating the product.

Falsification:

- Falsified if any requested actor or loss mode lacks an observable functional requirement and acceptance scenario.
- Falsified if two conforming implementations can produce different score, side-count, or terminal outcomes for the same configured geometry, seed, and tick input while both satisfying the written rules.
- Falsified if canopy/body overlap, x=400 landing, a threshold landing simultaneous with a bomb hit, blocked spawning, or restart seed derivation has more than one permitted outcome.
- Falsified if an RFC must add a new gameplay state, scoring event, threat behavior, or loss rule rather than merely select implementation structures and concrete configured geometry.

Deductions:

- If true, PRD-001 is product-complete enough for guarded activation and subsequent RFC work.
- The RFC may define modules, data structures, configured hitbox dimensions, rendering primitives, and test harness mechanics, but must preserve the PRD event semantics and defaults already fixed here.
- Implementation must remain locked until the separate Standard lifecycle gates complete; this Evidence alone neither activates the PRD nor authorizes code changes.

### Hypothesis 2 — Missing concrete geometry makes the PRD too ambiguous to activate

Evidence:

- The PRD delegates entity rectangle or circle dimensions to configuration and does not enumerate default hitbox width, height, or radius for the cannon, aircraft, bodies, canopy, and bomb.
- Barrel length, muzzle position, child-entity release offset, and visual dimensions are not assigned numeric defaults.
- Those values materially affect aiming feel, collision frequency, spawn-edge placement, and whether some seeded traces hit.

Falsification:

- Falsified as an activation blocker if the product contract intentionally treats geometry as centralized configuration while defining all state transitions and collision consequences independently of particular dimensions.
- Falsified if RFC acceptance can require one documented default configuration and use explicit test fixtures for geometry without changing any FR, NFR, acceptance outcome class, or user journey.
- Falsified if changing geometry is governed as balance/configuration evidence rather than an unrecorded semantic change.

Deductions:

- If selected, PRD-001 would need a revision containing every default hitbox and placement dimension before activation, followed by fresh independent evidence and Guardian review.
- This would improve reproducibility of a particular balance profile, but it would move a substantial portion of RFC/configuration design into the product artifact.
- The omission is a residual execution risk, yet it does not defeat activation because collision identity, ordering, outcomes, diagnostics, and config digest requirements are already fixed and test fixtures can make geometry explicit.

### Hypothesis 3 — Cross-platform determinism and performance promises are too strong for a Pygame MVP

Evidence:

- NFR-003 requires identical normalized gameplay event sequences across x86_64 Windows and Linux and arm64 macOS.
- NFR-001 requires an average of at least 58 rendered FPS over ten minutes on all three baselines.
- Input capture, floating-point motion, font/render behavior, and host load can vary across operating systems and architectures.

Falsification:

- Falsified if gameplay state advances only by fixed integer ticks, randomness is isolated from rendering, tests inject tick-indexed input, logs exclude presentation noise, and collision/event normalization is deterministic.
- Falsified if the performance run records explicit runtime, OS, configuration digest, seed, trace, and build revision and is executed in controlled baseline environments.
- Falsified if a failure on any baseline is treated as a release-gate failure rather than waived as environmental variance.

Deductions:

- If selected, the PRD would need weaker same-platform determinism and performance thresholds, reducing verification cost but also weakening one of its core maintainer outcomes.
- Under the written architecture-neutral invariants, the promises are demanding but falsifiable and therefore suitable requirements.
- The RFC must avoid unordered iteration and platform-dependent gameplay inputs; rendering differences may not enter the normalized gameplay event stream.

### Hypothesis 4 — The PRD over-specifies implementation and should be reduced before activation

Evidence:

- The artifact prescribes a 120 Hz fixed step, accumulator clamp, RNG ownership and call order, entity caps, retry timing, and detailed target priority.
- These choices narrow the implementation space and may constrain later tuning.

Falsification:

- Falsified if each prescription closes a player-visible fairness, replayability, stability, or acceptance ambiguity identified by the Brief.
- Falsified if alternative internals remain possible while still producing the exact required event stream and diagnostics.
- Falsified if removing these constraints would make AC-03, AC-08, AC-09, AC-10, or AC-11 non-deterministic or untestable.

Deductions:

- If selected, the PRD would become shorter but would push critical gameplay semantics back into the RFC and recreate independent-review ambiguity.
- The current detail is proportionate to a deterministic arcade ruleset whose collision ordering and timing are themselves product behavior.
- Balance parameters remain centralized and revisable through controlled evidence, preserving bounded flexibility.

## Induction — Selection and Activation Readiness

Selected hypothesis: Hypothesis 1 — the deterministic bounded ruleset is ready to become the active product contract.

Hypothesis 1 explains the artifact with the fewest new assumptions. Hypothesis 2 identifies the strongest residual gap, but the missing values are configuration and RFC realization choices inside already-defined collision semantics, not missing product outcomes. Hypothesis 3 describes verification cost rather than logical incoherence; the requirements explicitly make failures observable. Hypothesis 4 would trade away deterministic fairness and traceability that are central to the stated product and maintainer needs.

The exact reviewed revision is internally coherent at the product/gameplay level and is suitable for the separate guarded activation sequence. This support is revision-bound: any change after 2026-08-01T21:15:45.824794+00:00 requires fresh evidence. Readiness also remains conditional on active independent Evidence, complete applicable methodology coverage, and a fresh Guardian PASS; this draft Evidence cannot satisfy those gates until separately activated by the orchestrator.

## Trade-offs

- Deterministic specificity versus design latitude: collision priority, tick timing, and RNG order reduce implementation freedom but prevent divergent gameplay outcomes.
- Cross-platform confidence versus verification expense: three OS/architecture baselines materially improve release confidence but require real matrix access and disciplined normalization.
- Configurable geometry versus immediately frozen balance: leaving hitbox and placement dimensions to documented configuration speeds RFC design but requires the RFC and acceptance fixtures to record the effective configuration digest.
- Accessibility and IP safety versus nostalgic fidelity: silhouette, text, neutral naming, and original geometry reduce historical resemblance while preserving the defense loop.
- Bounded entities versus uninterrupted spawning: hard caps protect stability but can cause observable spawn denials, which the PRD deliberately logs and retries deterministically.
- Manual learnability evidence versus automation: SC-02 requires a five-person playtest; it cannot be replaced by unit tests and remains a release-evidence cost.

## Verdict

verdict: supports
congruence_level: 3

Role B supports guarded activation readiness for PRD-001 at exact revision 2026-08-01T21:15:45.824794+00:00. The conclusion is limited to product and gameplay requirement sufficiency. It does not score, activate, or mutate PRD-001; it does not authorize implementation; and it does not replace a fresh Guardian decision.

