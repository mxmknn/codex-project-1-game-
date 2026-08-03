---
depth: standard
id: EVID-055
kind: evidence
last_modified_at: 2026-08-03T20:30:44.543288+00:00
last_modified_by: codex-mcp-client/0.146.0-alpha.9.2
links:
- target: RFC-003
  relation: informs
status: draft
title: Independent final tester Prove — RFC-003 plus ADR-002 frozen candidate
---

# EVID-055: Independent Final Tester Prove — RFC-003 plus ADR-002 Frozen Candidate

## Structured Fields

evidence_type: final_candidate_test
verdict: contradicts
congruence_level: 3
confidence: 0.999
parent_id: RFC-003

## Review Metadata

reviewer_role: tester
reviewer_identity: forgeplan_tester/final-prove-20260803-a
generator_identity: forgeplan_coder/operation-skyshield-candidate-20260803
review_verdict: BLOCKER
reviewed_artifact_id: RFC-003
reviewed_artifact_status: active
reviewed_artifact_updated_at: 2026-08-02T11:22:22.597423+00:00
controlling_refinement_id: ADR-002
controlling_refinement_status: active
controlling_refinement_updated_at: 2026-08-03T20:09:55.988587+00:00
base_revision: 4b825dc642cb6eb9a060e54bf8d69288fbee4904
head_revision: 891d8d011263ba5c7be1c325bae274d8e08c5688
wheel_sha256: 942ccd74637ebb5697e03dfd5ed385264728415c2935b802a0f42c197ffb82ab

This is an independent, read-only Role B tester review of the exact non-empty staged candidate tree. The reviewer is distinct from the coder, architecture/oracle reviewers, security reviewer, and Guardians. No source, test, resource, PRD, RFC, ADR, pipeline, staging, or activation mutation was performed. Temporary isolated virtual environments and outputs under /private/tmp were used only for execution; this draft Evidence and its pre-created informs relation to RFC-003 are the sole project mutations.

## Frozen Target

- Governing RFC: active RFC-003 at exact updated_at `2026-08-02T11:22:22.597423+00:00`, projection SHA-256 `2bd7c041bc632eeffb62de26f7edb23d0b7d1ba875501cba6ac21616c1f0ab83`.
- Controlling refinement: active ADR-002 at exact updated_at `2026-08-03T20:09:55.988587+00:00`, projection SHA-256 `f54daab281e570b39640a764f8c1e66c1038493277b3347176dd8f51af0fadf4`.
- Code base: canonical empty tree `4b825dc642cb6eb9a060e54bf8d69288fbee4904`.
- Candidate head: staged tree `891d8d011263ba5c7be1c325bae274d8e08c5688`; `git diff --cached --stat` reported 30 files, 1336 insertions, and 27 deletions. The claimed change is non-empty.
- Clean final wheel: `/private/tmp/operation-skyshield-adr002-final-dist/operation_skyshield-1.0.0-py3-none-any.whl`, SHA-256 `942ccd74637ebb5697e03dfd5ed385264728415c2935b802a0f42c197ffb82ab`.

## Exact Commands and Results

1. Normative full suite:

`env DYLD_FRAMEWORK_PATH=/tmp/operation-skyshield-python-3.12.10/isolated/Library/Frameworks SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy PYTHONDONTWRITEBYTECODE=1 /private/tmp/operation-skyshield-wave1-venv/bin/python -m pytest -p no:cacheprovider -q`

Result: CPython 3.12.10, Pygame 2.6.1 / SDL 2.28.4; `60 passed in 1.85s`.

2. ADR-specific suite:

`... python -m pytest -p no:cacheprovider -q tests/test_adr002.py`

Result: `11 passed in 0.15s`. This covers both signed parent-removal Bomb velocity directions, parent culling/absence, denial/RNG invariance, Parachutist zero horizontal velocity, amended resource bytes, exact trace limit, bounded L+1 read, physical sparse L/L+1, and production CLI limit propagation.

3. Installed-wheel parity:

The exact wheel was installed with `--no-index --no-deps` into a clean CPython 3.12.10 environment; the exact local Pygame 2.6.1 arm64 wheel was then installed. Counts were exactly 15 top-level production Python modules and 92 resource files. Per-file SHA-256 comparison between source and clean-wheel modules returned `MODULE_PARITY_EXIT=0`; the 92-file resource comparison returned `RESOURCE_PARITY_EXIT=0`.

Frozen resource results:
- config-v1: `22e96a738b89c87bf47c1c108a13c7900f48eacfdb1562a5468c6f1696e43c80`
- events-v1: `c88f5d2d6ed387ad21ae22afd4a22c1c932cd749df0eefdfb30d8b8f72f86fb3`
- fixture-manifest-v1 schema: `d30fda3f1aa2630784d175c63b312455c6fa5dbe70f8bdbbf9060e7266a651d3`
- snapshot-v1: `795848a402ae8044c8a7d75a4c9e74376b41af1081c22f7066e661739b36b273`
- trace-v1: `7e644bfd6984a43d45fbee4c78d47b64e3fcc2f2de517c62a8154171b372e2ac`
- 84-row fixture manifest: `11541143207f93a3b8ee97d9d04f3a70b39fa425a929a3af7b5b6c2135f29536`

4. Frozen public CLI:

Installed-wheel `--help` produced exactly 1084 bytes / SHA-256 `1b3b5b608733b8abe8f543503991a941e6daceba4d532b46c17892975b7a50a4`; `--version` produced exactly 26 bytes / SHA-256 `6fb0d0381e74fe9a711932662ab78667286c77ba40dacd372ae8b9d4296ee8a6`. Both matched packaged fixtures byte-for-byte.

5. Headless isolation and replay:

A separate clean CPython 3.12.10 environment installed the candidate wheel with `--no-deps` and no Pygame. Importing `operation_skyshield.headless` and `input_trace` reported `pygame_loaded False`. Two installed-wheel replays of `accepted-start-exit-esc.jsonl` were byte-identical to one another and to `start-exit-shared.jsonl`, SHA-256 `94a43f813552c59343c6ee171e02e504a9537616e76660d706aaf10cb262d1c4`.

6. Interactive/control/render smoke:

Under SDL dummy, an installed-wheel script rendered immutable START, PLAYING, and GAME_OVER states, normalized LEFT_DOWN plus FIRE_DOWN, flipped an 800x600 surface, and exited cleanly. Result: `interactive_states=START,PLAYING,GAME_OVER controls=LEFT_DOWN,FIRE_DOWN render=800x600 PASS`.

7. Output fault injection:

Using a valid frozen trace and installed wheel, independent patches injected open, fsync, and replace OSError failures. All returned status 4 but incorrectly emitted `OUTPUT_WRITE_FAILED/GAMEPLAY_WRITE`. A BrokenPipe before the first complete record also emitted `OUTPUT_WRITE_FAILED`; a BrokenPipe after one accepted full record returned status 4, made two writes, and emitted stderr. The RFC/frozen fault matrix instead requires OPEN/FSYNC/REPLACE-specific codes, `OUTPUT_BROKEN_PIPE_EMPTY` before the first complete record, and status 0 with suppressed stderr after a complete record.

8. No-clobber race:

An injected race created `RACE-CONTENT` at the destination after the candidate's `target.exists()` check and immediately before its `os.replace`. Candidate result was `status 0`, `race_sentinel_preserved False`, and the target was overwritten with gameplay SHA-256 `94a43f...`. RFC-003 requires a no-clobber final operation and status 4 while preserving the race-created target.

9. Release manifest rejection:

Installed-wheel headless execution supplied the known invalid JSON fixture `reject-json-invalid.jsonl` as `--release-manifest`. Result was status 0 and valid gameplay SHA-256 `94a43f...`. Direct resource enumeration found only `manifests/fixtures-v1.json`; no packaged release-v1/assets-v1/license file exists.

## Findings

1. **HIGH / BLOCKER — the frozen output fault matrix is not implemented.** `cli.main` collapses every `OSError` and `BrokenPipeError` to `OUTPUT_WRITE_FAILED/GAMEPLAY_WRITE`. It cannot produce the mandated OPEN, FLUSH, FSYNC, REPLACE, BROKEN_PIPE_EMPTY, or BACKPRESSURE_TIMEOUT outcomes. Direct injections falsified five required branches, including the special clean-success BrokenPipe-after-one-record rule. Green unit tests do not cover the packaged `fixtures/output/fault-matrix.json` contract.

2. **HIGH / BLOCKER — file output is not no-clobber and can overwrite a race-created user file.** `_AtomicSink.commit` performs a check-then-`os.replace`; it does not use a no-clobber primitive. The deterministic race probe overwrote the injected sentinel and returned success, directly violating RFC-003's output safety contract and its frozen `race-created-target-no-overwrite` case. Parent-directory fsync and its EINVAL/ENOTSUP nonfatal diagnostic behavior are also absent.

3. **HIGH / BLOCKER — the release-manifest and CandidateIdentity boundary is absent.** A supplied arbitrary invalid release-manifest is merely read and ignored, while the omitted default does not load a packaged `release-v1.json`. The required release/assets/license resources are absent and diagnostic identity defaults to `development-unreleased`. Therefore candidate/resource/digest/manifest mismatch exit 3, build/runtime identity binding, license/provenance binding, and manifested release reproducibility are not certified.

4. **HIGH / BLOCKER — interactive backpressure ownership is missing.** RFC-003 requires a bounded queue of 1024 complete records, synchronous drain without drop/reorder, and a two-second no-progress timeout. `run_app` directly invokes `event_sink(raw)`; there is no queue, progress timer, backpressure state, or `OUTPUT_BACKPRESSURE_TIMEOUT` path. The packaged fault case cannot pass.

5. **PASS — the gameplay core and ADR-002 repair are strong at the tested seams.** All 60 tests pass on the normative runtime; the signed pending Bomb velocity survives parent removal in both directions; the exact 64 MiB trace L/L+1 boundary passes; schemas and 84-fixture manifest match independent hashes; headless stays Pygame-free; replay is deterministic; and installed source/wheel bytes are identical.

6. **PASS — the basic interactive MVP is executable.** START/PLAYING/GAME_OVER visuals, 800x600 rendering, cannon controls, and Pygame dummy startup/quit execute without error. This does not offset the release-blocking output and identity failures.

## Competing Hypotheses

### H1 — Green tests and wheel parity are sufficient for release PASS

Prediction: all frozen required fault branches and manifest rejection paths are represented and pass. Falsified: the full suite is green while direct probes violate multiple packaged fixture rows and RFC completion criteria.

### H2 — Output errors may share one generic code without semantic harm

Prediction: exact closed error mapping, BrokenPipe ownership, no-clobber behavior, and atomic cleanup are not normative. Falsified by RFC-003's explicit byte protocol, exit table, output section, test architecture, completion criteria, and packaged fault matrix.

### H3 — ADR-002 is correct but the broader candidate is not release-complete

Prediction: D1/D3, schemas, replay, and Pygame smoke pass while unrelated RFC release-hardening seams remain open. All observations match. Selected.

## Verdict

**BLOCKER / contradicts at CL3.** The frozen head is not eligible for activation, Ship, merge certification, or release despite 60/60 green tests. Required output fault semantics permit silent overwrite and wrong public diagnostics, and the release-manifest/CandidateIdentity boundary is not enforced. Repair must remain with the coder; a fresh frozen tree and distinct independent tester rerun are required afterward. Do not activate EVID-055 as supporting PASS evidence.

## Required Remediation

- Implement typed output failures with exact code/stage/exit mapping for open, write, flush, fsync, replace, BrokenPipe-before-first-record, BrokenPipe-after-record clean success, diagnostic ordering, and backpressure timeout.
- Replace check-then-replace with a platform-correct no-clobber commit, preserve a race-created destination, fsync parent directories, and implement the allowed parent-fsync diagnostic exception.
- Add and validate the governed release-v1/assets-v1/license resources, bind CandidateIdentity to the selected manifest and exact build/resource digests, reject invalid external manifests, and run default packaged-manifest validation before initialization/output.
- Add tests that consume every packaged output fault-matrix row and invalid release-manifest/digest branch; rebuild a clean wheel and repeat exact parity, suite, fault, replay, and smoke probes.

## Congruence Level Justification

CL3 is warranted because the review executed the exact staged tree and clean wheel under the normative CPython/Pygame/SDL runtime, checked every source/wheel module and resource byte, exercised frozen CLI and replay bytes, verified headless dependency isolation, rendered all three user-facing lifecycle screens, directly reproduced ADR-002 boundary cases, and falsified mandatory output and release-manifest behavior through deterministic fault injection. The BLOCKER is revision-bound and independently reproducible.

