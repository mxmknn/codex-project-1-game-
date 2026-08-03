---
depth: tactical
id: EVID-054
kind: evidence
links:
- target: RFC-003
  relation: informs
status: draft
title: Independent code review — RFC-003 plus ADR-002 frozen candidate
---

# EVID-054: Independent Code Review — RFC-003 plus ADR-002 Frozen Candidate

## Structured Fields

evidence_type: implementation_audit
verdict: contradicts
congruence_level: 3
confidence: 0.995
parent_id: RFC-003

## Review Metadata

reviewer_role: code-reviewer
reviewer_identity: forgeplan_reviewer/code-reviewer-20260803-a
generator_identity: forgeplan_coder/operation-skyshield-wave3-adr002
review_verdict: BLOCKER
reviewed_rfc_id: RFC-003
reviewed_rfc_updated_at: 2026-08-02T11:22:22.597423+00:00
reviewed_rfc_status: active
reviewed_adr_id: ADR-002
reviewed_adr_updated_at: 2026-08-03T20:09:55.988587+00:00
reviewed_adr_status: active
code_base_revision: 4b825dc642cb6eb9a060e54bf8d69288fbee4904
code_head_tree: 891d8d011263ba5c7be1c325bae274d8e08c5688
target_diff_nonempty: true

This reviewer is independent of the implementation coder, RFC/ADR authors, Phase-0 oracle, architect reviewers, security reviewer, tester, and Guardians. The review was physically read-only for product source, tests, resources, Git index, and planning artifacts. The only mutations are this draft Evidence and its `informs` relation to RFC-003. It does not activate itself.

## Scope and Method

The frozen target is the complete 15-module candidate tree at the exact base/head pair above, governed by active RFC-003 and the active ADR-002 refinement. Review covered lifecycle and phase order, PCG and denial draw behavior, caps, collision/terminal precedence, ADR D1-D3, manual CLI grammar and output ownership, immutable carriers, canonical schema/fixture consumption, Pygame isolation/input clock/render integration, all tests, and all 92 packaged resource files.

The staged diff is non-empty and `git write-tree` reproduced `891d8d011263ba5c7be1c325bae274d8e08c5688`. Product files were not edited or staged by this reviewer.

## Findings

1. **HIGH — The candidate does not establish or validate the required release identity/resource trust root.** RFC-003 requires omitted `--release-manifest` to load packaged `manifests/release-v1.json`, requires supplied release bytes to receive canonical/schema/digest checks, and requires that selected release manifest bind schemas, fixture manifest, assets, licenses, runtime, build and Evidence identifiers before initialization. The package contains only `manifests/fixtures-v1.json`; there is no release manifest, asset manifest, licenses directory, or lock file. In `cli.py:243-244`, an explicitly supplied release manifest is merely read and discarded. The default path loads no release manifest at all. `validate_schema_resources()` and `validate_fixture_manifest()` are never called from CLI dispatch, and diagnostics synthesize `build_digest="0"*64`, `build_revision="uncommitted"`, and `acceptance_manifest_id="development-unreleased"` instead of consuming a validated identity. A targeted headless invocation passed `README.md` as `--release-manifest` and returned status 0 with 815 gameplay bytes and empty stderr. This defeats candidate-identity mismatch detection and allows execution against an unbound resource tuple. Release/Prove certification is blocked.

2. **HIGH — `run_headless` can execute more PLAYING calls than the global `--ticks` budget across sessions.** RFC-003 freezes T as the maximum total PLAYING calls across all sessions and requires the `played < T` check before consuming a command at a PLAYING address. `headless.py:85-102` consumes any exact-address group before checking `playing_calls < ticks`; the budget guard is used only for synthesized empty commands. A deterministic two-session probe with T=1, immediate natural GAME_OVER in session 0, restart, and an exact session-1 tick-0 exit was statically accepted and completed with `playing_calls=2`, final state EXIT. Thus the same accepted trace can exceed its declared work budget and produce extra canonical gameplay output.

3. **HIGH — The frozen output/error protocol is only partially implemented.** RFC-003 requires the two BrokenPipe branches, exact stage-specific output codes, no-clobber replacement, parent-directory fsync, diagnostic temp setup before simulation, ordered two-file finalization, and a bounded 1024-record interactive queue with a two-second no-progress failure. `cli.py:199-218` uses a check-then-`os.replace` race and never fsyncs the parent; `cli.py:263-308` creates/commits diagnostics only after gameplay has already committed; `cli.py:326-328` collapses all OSError/BrokenPipe failures into `OUTPUT_WRITE_FAILED/GAMEPLAY_WRITE`. There is no clean-success BrokenPipe-after-one-record branch, no `OUTPUT_OPEN_FAILED`, `OUTPUT_FLUSH_FAILED`, `OUTPUT_FSYNC_FAILED`, `OUTPUT_REPLACE_FAILED`, `OUTPUT_BROKEN_PIPE_EMPTY`, or `OUTPUT_BACKPRESSURE_TIMEOUT` mapping, and `app.py:66-87` writes synchronously without the required bounded queue. Existing tests exercise one happy atomic file write but no injected open/flush/fsync/replace, race, short-write, BrokenPipe, backpressure, or two-sink ordering cases. Output-integrity acceptance is blocked.

4. **MEDIUM — `CanonicalSnapshot` is not deeply immutable at its public constructor boundary.** Unlike `GameState`, `CanonicalSnapshot` has no `__post_init__` validation. `dataclasses.replace(snapshot, entities=mutable_list)` succeeds, and mutating that list afterward changes `snapshot.entities`; hashing then fails with `TypeError`. This contradicts RFC-003's requirement that every public carrier reject mutable collections and remain hash/encoding stable. The existing model test attacks `FrozenObject` and `GameState` but never the snapshot constructor.

5. **LOW — Duplicate command-kind rejection reports the wrong physical record when the repeat is not adjacent.** `input_trace.py:175-176` always reports `group.first_record_index + 1` after detecting duplicate kinds. For a group with LEFT_DOWN, RIGHT_DOWN, LEFT_DOWN on physical lines 3,4,5, the parser reports `TRACE_DUPLICATE_RECORD` at line 4 instead of the first offending duplicate at line 5. This violates the frozen first-offending-record rule and is not represented in the current rejection fixtures.

6. **PASS — ADR-002 D1-D3 are mechanically present and internally consistent in the repaired tuple.** `PendingRelease.child_vel_x_q` is required and I64-validated; phase 4 captures signed Bomber velocity or explicit Parachutist zero; phase 3 creates children from the pending record without a parent lookup; snapshot/event encoding includes the lexicographically ordered field. Both packaged and fixture schema copies reproduce the active oracle digests (`events=c88f5d2d...6fb3`, `snapshot=795848a4...b273`), the 84-row fixture manifest validates at digest `11541143...9536`, and `TRACE_MAX_BYTES` is exactly 67108864 with size-first bounded CLI reading. The dedicated parent-removal, denial/no-RNG, serialization, dual-schema, and exact-limit tests pass.

7. **PASS with test-depth concern — Core phase order and basic UI integration are coherent, but coverage is materially narrower than the active RFC completion matrix.** Direct inspection confirmed the ten visible phases, global-before-subtype caps, Bomb/Canopy/Body/Helicopter/Bomber projectile priority, BOMB/LEFT/RIGHT terminal priority, integer PCG, lazy Pygame import, exact 800x600 non-resizable surface, fixed clock mapping, start/game-over overlays, and diagnostic separation. However the 60-test suite lacks broad admitted aircraft RNG/order vectors, cap permutations, collision tie matrices, multi-projectile same-tick cases, complete multi-session/budget lifecycle, public-snapshot alias attacks, full output fault injection, release identity, clean-wheel parity, performance/stress, and empirical accessibility/IP gates required by RFC-003.

## Commands and Exact Results

- `forgeplan health` — 59 artifacts before this audit; project reported attention items but no command failure.
- `forgeplan get RFC-003` / `forgeplan get ADR-002` — exact active revisions matched the target metadata above.
- `git write-tree` — `891d8d011263ba5c7be1c325bae274d8e08c5688`.
- `git diff --cached --quiet` — exit 1, proving the frozen candidate diff is non-empty.
- `find src/operation_skyshield -maxdepth 1 -name '*.py' | wc -l` — 15.
- `find src/operation_skyshield/resources -type f | wc -l` — 92; manifest listing contained only `manifests/fixtures-v1.json`.
- `DYLD_FRAMEWORK_PATH=/tmp/operation-skyshield-python-3.12.10/isolated/Library/Frameworks /private/tmp/operation-skyshield-wave1-venv/bin/python3.12 -m pytest -q` — `60 passed in 2.61s`.
- `git diff --cached --check` — exit 0, no whitespace errors.
- Resource validation probe under CPython 3.12.10 — five schema digests matched; fixture count 84; manifest digest `11541143207f93a3b8ee97d9d04f3a70b39fa425a929a3af7b5b6c2135f29536`; trace limit 67108864.
- Invalid release-manifest probe under CPython 3.12.10 — `rc=0`, `stdout_len=815`, `stderr=b''` when `README.md` was supplied as the manifest.
- Cross-session budget probe under CPython 3.12.10 — `budget=1`, `playing_calls=2`, `final=EXIT`.
- Snapshot alias probe under CPython 3.12.10 — mutable list changed `CanonicalSnapshot.entities`; hashing raised `TypeError`.
- Duplicate-kind record probe — `TRACE_DUPLICATE_RECORD 4`; first offending physical line was 5.

## Competing Hypotheses

### H1 — Green tests and exact ADR resources are sufficient for candidate PASS

Falsified. The tests do pass and ADR D1-D3 bytes reproduce, but independent probes demonstrate unvalidated release identity and a global tick-budget violation, while output fault semantics required for acceptance are absent.

### H2 — Missing release artifacts are delivery-only and cannot affect runtime correctness

Falsified. The public CLI exposes `--release-manifest`, the active RFC makes validation pre-initialization normative, and arbitrary non-manifest bytes are accepted with a successful gameplay stream. Candidate identity shown in diagnostics is synthetic rather than selected-resource-derived.

### H3 — Tick budget is enforced statically by per-session tick values

Falsified. Static `group.tick < T` does not enforce a maximum total across restarted sessions; the reproduced trace executes two PLAYING calls with T=1.

## Verdict

**BLOCKER / contradicts at CL3.** The ADR-002 repair itself is sound, and the current 60 tests are green, but the frozen candidate cannot pass independent Prove or Ship while HIGH findings 1-3 remain. Repair the release/resource identity path, enforce the global headless budget before any PLAYING-address dispatch, implement the frozen output/error ownership rules, then add focused regressions for findings 1-5 and rerun independent audit on a new frozen tree.

## Residual Risks

After the blockers are repaired, clean-wheel resource parity, Pygame-absent headless execution from the wheel, output fault injection, saturated core performance, long interactive FPS, accessibility/learnability, font/license provenance, and original-expression checks remain independent Prove obligations. This Evidence must remain draft until explicit user approval and must not be used as supporting PASS evidence.


