---
depth: tactical
id: EVID-024
kind: evidence
links:
- target: RFC-001
  relation: informs
status: draft
title: Fresh system-dev review — RFC-001 lifecycle clock and pre-Green executability
---

# EVID-024: Fresh System-Dev Review — RFC-001 Lifecycle Clock and Pre-Green Executability

## Structured Fields

evidence_type: audit
verdict: contradicts
congruence_level: 3
confidence: 0.98
parent_id: RFC-001

## Review Metadata

reviewer_identity: rfc-reviewer/system-dev-20260802-c
reviewer_role: system-dev
generator_identity: forgeplan_creator/rfc_lifecycle_resolver
reviewed_artifact_id: RFC-001
reviewed_artifact_updated_at: 2026-08-01T23:16:24.051576+00:00
reviewed_adr_id: ADR-001
reviewed_adr_updated_at: 2026-08-01T23:16:24.116178+00:00
review_verdict: BLOCKER

## Measurement

Fresh independent Role B system-development review of the exact frozen RFC-001 and ADR-001 revisions above against active PRD-001 at `2026-08-01T22:32:40.828745+00:00` and prior concern lineage EVID-018, EVID-019, EVID-020, and EVID-022. The reviewer did not generate the targets and did not edit RFC-001, ADR-001, PRD-001, source, tests, score, activation, target status, or phase.

Observed ground truth and checks:

- `forgeplan health` reported 26 artifacts before this Evidence was created, with RFC-001 and ADR-001 still draft; unrelated duplicate-Evidence and advisory phase findings do not determine this verdict.
- `forgeplan get RFC-001 --json | jq '{id,updated_at,status,depth}'` returned `RFC-001`, `2026-08-01T23:16:24.051576+00:00`, `draft`, `standard`.
- `forgeplan get ADR-001 --json | jq '{id,updated_at,status,depth}'` returned `ADR-001`, `2026-08-01T23:16:24.116178+00:00`, `draft`, `standard`.
- `forgeplan get PRD-001 --json` confirmed active PRD-001 at `2026-08-01T22:32:40.828745+00:00`.
- Direct reads covered all 725 RFC lines, all 288 ADR lines, all 468 active PRD lines, the Role B reviewer template, and the findings in EVID-018/EVID-019/EVID-020/EVID-022.
- Frozen projection SHA-256 values were RFC `88978b514cfcd9c28faae7b9ce8c325623f87d7d38b8b58d5c889615aa1a4dfb`, ADR `be35b403e4cc70381000176f7003e748ed1817f7c375d48b7c20f6c6fe85353a`, and PRD `938dacd35e07adb0516e01aed233a8d6bebf580ef39a4b017f34a0478f9d3b03`.
- RFC and ADR hashes differ from EVID-022's frozen RFC `12d3e5331649169264c62cb6c1f3c62acef4cf06f4131b34d77790a8d42105db` and ADR `98659c9df93c8aff7195603cf67ec8962bf2de7401416820caf9677b8afad485`, establishing non-empty remediation revisions.
- `forgeplan validate RFC-001` and `forgeplan validate ADR-001` each returned `PASS -- 0 error(s), 0 warning(s)`; those are structural checks, not implementation-executability proof.
- `git diff -- <RFC> <ADR> <PRD>` produced no output at review time, so the frozen projections were stable against the repository index.

## Result

The revision now fixes the exact initial START value, all origin-specific exit projections, lifecycle control addresses, headless EOF/budget/session-count behavior, public CLI grammar, output ownership, and an extensive pre-Green fixture gate. Those changes materially resolve EVID-020 findings 1–2 and EVID-022 findings 1–5 at the prose-contract level. However, the live clock is not rebased at session creation/restart, the declared headless dependency graph cannot implement its own optional diagnostic summary, and the canonical Q1.30 table still depends on an unfrozen derivation/tolerance choice. These are executable boundary conflicts, so the verdict is BLOCKER.

## Findings

1. **BLOCKER — live clock/session semantics retain START and GAME_OVER dwell time, with no specified rebase.** The clock algorithm initializes one `epoch_ns`, then on every loop monotonically adds accepted time to both `accepted_elapsed_units` and `accumulator_units`. Lifecycle normalization deliberately ignores that clock for ENTER, and START->PLAYING/restart defers tick 0, but no clause resets or rebases the epoch, previous sample, accepted units, accumulator, or pending render cadence when ENTER is accepted. Consequently a user who waits on START or GAME_OVER can begin the next session with a large accumulated simulation debt; the first PLAYING poll can be addressed hundreds of ticks ahead while the core is at tick 0. A coder must choose among preserving dwell time, clearing only the accumulator, clearing both accumulator and addressing epoch, or maintaining a per-session offset. Those choices produce different live timing, command addresses, trace bytes, spawn schedules, and AC-01/AC-02 behavior. Freeze the exact clock state transition on both START ENTER and GAME_OVER ENTER, including whether the transition-frame delta is retained, and add fake-clock/live-to-trace vectors after nonzero dwell and after a clamped stall. Mirror that decision in ADR-001.

2. **HIGH — headless diagnostic-summary support conflicts with the normative module/import graph.** The public CLI permits `--diagnostic-summary DEST` in headless mode and requires exactly one summary after finalization. The exact module list assigns summary and sanitized-error-record ownership to `diagnostics.py`, but the dependency rule says headless selection imports `headless/config` and specifically does not import `diagnostics`; `headless.py` itself may depend only on `input_trace,simulation,events,config,model`. Implementing the headless summary therefore requires either duplicating its schema/encoding in cli/headless, importing the prohibited module, or changing the stated ownership/dependency graph. Select one owner and legal dependency path, define the headless DiagnosticProjection values for unavailable interactive fields such as FPS/render/clamp, and include that path in the Pygame-absent subprocess and CLI summary fixtures.

3. **HIGH — the pre-Green direction oracle is mandatory but not derivable from a frozen rule.** RFC-001 requires exact bytes for 151 Q1.30 direction entries and says squared magnitude must be within an “independently frozen tolerance,” but neither RFC-001, ADR-001, nor active PRD-001 specifies the source precision, sine/cosine evaluation method, component rounding rule, or the tolerance value. The non-coder Phase-0 author must therefore invent canonical gameplay inputs before Green. Different legitimate high-precision libraries and rounding/tolerance choices can produce different table bytes, projectile origins/velocities, collision outcomes, fixture digests, and candidate identity. Independent authorship prevents coder self-confirmation but does not make the oracle deterministic. Freeze the derivation algorithm and precision/rounding/tolerance in the RFC/ADR, or include all 151 normative integer pairs and their digest in the reviewed decision, before requiring a pre-Green fixture manifest.

4. **Resolved — prior initial/exit/control/headless/CLI concerns are otherwise closed.** `PRESESSION_RNG_STATE=0` and every initial field are exact; START, PLAYING, and GAME_OVER exits now specify command envelope, returned state, snapshot session/tick, retained fields, RNG behavior, and byte fixtures. State-aware live normalization fixes target-session `-1`, first-edge selection, mixed polls, held filtering, and ordinals. Trace `session_count`, explicit exit, natural GAME_OVER EOF, PLAYING budget exhaustion, unreachable commands, and no-implicit-EXIT behavior are total. The long-option grammar, resource defaults, sink ownership, path collisions, overwrite/no-clobber, atomic ordering, BrokenPipe branches, stderr ownership, and exit precedence are materially executable apart from Finding 2's module seam.

5. **Residual empirical risk is correctly deferred.** Real OS/Pygame delivery, M1–M3 FPS and timing, accessibility, learnability, silhouette identification, balance, provenance, and original-expression review remain candidate-bound independent Prove work. They are not used as the basis for this BLOCKER and must not be converted into pre-implementation pass claims.

## Interpretation

This tactical draft Evidence informs RFC-001 only. It records a fresh independent implementation-executability review of the exact frozen RFC/ADR revisions. It is not a Guardian decision, methodology score, Evidence activation, RFC/ADR activation, target edit, phase transition, build unlock, implementation authorization, source/test edit, or release approval. Resolve Findings 1–3 in the paired RFC/ADR, freeze the new exact revisions, and dispatch a fresh independent reviewer.

## Congruence Level Justification

`congruence_level: 3` is warranted because the review directly inspected the exact canonical RFC and ADR, active PRD ground truth, prior independent concern lineage, repository operating contract, reviewer template, lifecycle API and projections, trace/headless state machine, live clock/input normalization, exact CLI/dependency boundary, and pre-Green oracle requirements. The verdict rests on concrete incompatible or absent executable contracts at public and canonical boundaries rather than on unimplemented empirical proof.

