---
depth: tactical
id: EVID-053
kind: evidence
links:
- target: RFC-003
  relation: informs
status: draft
title: Independent security and reliability audit — RFC-003 plus ADR-002 candidate
---

# EVID-053: Independent Security and Reliability Audit — RFC-003 plus ADR-002 Candidate

## Structured Fields

evidence_type: independent_security_reliability_candidate_audit
verdict: contradicts
congruence_level: 3
confidence: 0.997
parent_id: RFC-003

## Evidence Identity and Frozen Scope

reviewer_role: security-expert
reviewer_identity: security-expert/skyshield-final-20260803-a
generator_identity: forgeplan_coder/operation-skyshield-candidate-20260803
review_verdict: BLOCKER
target_artifact_id: RFC-003
target_artifact_status: active
target_artifact_updated_at: 2026-08-02T11:22:22.597423+00:00
controlling_refinement_id: ADR-002
controlling_refinement_status: active
controlling_refinement_updated_at: 2026-08-03T20:09:55.988587+00:00
active_prd_id: PRD-001
base_tree: 4b825dc642cb6eb9a060e54bf8d69288fbee4904
head_tree: 891d8d011263ba5c7be1c325bae274d8e08c5688
frozen_diff_nonempty: true
candidate_release_gate: blocked

This is a physically read-only specialist review of the candidate frozen between the canonical empty-tree base and exact head tree above, governed by active RFC-003 and active ADR-002. The reviewer is distinct from the candidate generator, prior architecture/oracle reviewers, and Guardian identities. No product source, tests, resources, Git state, planning decision, lifecycle state, pipeline state, or activation was changed. The only intended repository mutation is this new draft Evidence plus its `informs` relation to RFC-003.

## Measurement and Commands

- `forgeplan health` reported 59 artifacts before this Evidence and no health command mutation.
- `forgeplan get RFC-003` reported active/standard at exact `updated_at=2026-08-02T11:22:22.597423+00:00`; `forgeplan get ADR-002` reported active/standard at exact `updated_at=2026-08-03T20:09:55.988587+00:00`.
- `git rev-parse '4b825dc642cb6eb9a060e54bf8d69288fbee4904^{tree}'` returned the declared base; `git write-tree` returned exact frozen head `891d8d011263ba5c7be1c325bae274d8e08c5688`; the diff was non-empty with 208 files and 15,051 inserted lines.
- Normative runtime command: `DYLD_FRAMEWORK_PATH=/tmp/operation-skyshield-python-3.12.10/isolated/Library/Frameworks /private/tmp/operation-skyshield-wave1-venv/bin/pytest -q` returned `60 passed in 3.16s` under `Python 3.12.10`.
- Headless dependency probe used CPython 3.12.10 with `-S` and `PYTHONPATH=src`: canonical accepted trace returned status 0, 815 stdout bytes, empty stderr, and `pygame` absent from `sys.modules` before and after execution.
- Trace fault probe results were exact: over-limit `b"a\nb\xff"` at limit 3 -> `TRACE_SIZE_LIMIT`, record 2; BOM -> `TRACE_BOM`, record 1; CRLF -> `TRACE_CRLF`, record 1; invalid UTF-8 -> `TRACE_UTF8_INVALID`, record 1; duplicate key -> `TRACE_DUPLICATE_KEY`, record 1.
- Invalid release manifest probe passed `b"not-json\n"` through `--release-manifest`; the process returned status 0, emitted 815 gameplay bytes, and emitted no stderr.
- Hardlink probe made the requested output a hardlink alias of the supplied external config; `_validate_paths` accepted it rather than raising `PATH_COLLISION`.
- No-clobber race probe created a target after `_AtomicSink.commit()`'s existence check and immediately before its `os.replace`; the race-created bytes `b"attacker\n"` were overwritten by `b"candidate\n"`.
- Broken-pipe probes failed stdout before the first complete record and after one complete record. Both returned status 4 and the same `OUTPUT_WRITE_FAILED/GAMEPLAY_WRITE` stderr record. The frozen fault matrix instead requires `OUTPUT_BROKEN_PIPE_EMPTY` for the first branch and status 0 with suppressed stderr after a complete record.
- Oversized external-config probe supplied 4,194,305 bytes. The entire path was read and the process returned `RESOURCE_NONCANONICAL`; the frozen protocol requires a bounded `L+1` read and `RESOURCE_TOO_LARGE` precedence.
- Resource inventory found only `manifests/fixtures-v1.json`; no packaged `release-v1.json`, `assets-v1.json`, licenses manifest, or lock-bound release record exists. Call-site search found `validate_schema_resources()` and `validate_fixture_manifest()` only in tests, while runtime `--release-manifest` merely calls `_regular_input()` and discards its bytes.
- Source search found no socket/network client, subprocess download, shell execution, `eval`, `exec`, or pickle use in production. Requested output files and explicitly supplied input paths are the only application filesystem surfaces found.

## Findings

### F-01 — HIGH — `--release-manifest` is a non-validating trust bypass

`cli.main()` reads an externally supplied release manifest and discards the bytes without canonical parsing, schema validation, digest validation, candidate identity binding, or resource selection. A deliberately invalid manifest completed successfully and produced normal gameplay. Packaged schema and fixture-manifest verification functions exist but are never called by runtime dispatch, and the resource tree lacks the RFC-mandated release/assets/license manifest family. Diagnostic `CandidateIdentity` publishes compile-time digest constants and `development-unreleased` defaults without proving the packaged bytes that those constants claim to identify. This violates RFC-003's requirement that all selected resources, schemas, manifests, and digests validate before initialization/output and permits a caller to believe a run is manifest-bound when it is not.

Required remediation: fail closed before model construction; canonical-size-bound and schema-validate the supplied release manifest; bind and verify every selected packaged/external resource and CandidateIdentity member; add the mandated release/assets/license/lock metadata and source/wheel parity proof; invoke packaged schema and fixture-manifest integrity validation in runtime candidate admission.

### F-02 — HIGH — no-clobber is check-then-replace and overwrites a race-created target

Without `--overwrite`, `_AtomicSink.commit()` checks `target.exists()` and then calls unconditional `os.replace()`. The check and replacement are not atomic. The fault probe inserted a target between them and observed that candidate output replaced the attacker's file. This directly falsifies RFC-003 and the frozen `race-created-target-no-overwrite` oracle, which require a no-clobber operation and preservation of the race-created target.

Required remediation: use an OS-backed atomic no-replace primitive or an equivalent exclusive-link/rename protocol with verified semantics; preserve the exact race-created target; map the failure to `OUTPUT_REPLACE_FAILED`; test concurrent target creation rather than only pre-existing targets.

### F-03 — HIGH — external non-trace inputs are read without a pre-allocation byte ceiling

`_regular_input()` calls `Path.read_bytes()` before the 4 MiB canonical-resource gate in `parse_canonical_json()`. Config, directions, and release-manifest files can therefore force allocation proportional to attacker-controlled file size before rejection. Directions and release manifests can be arbitrarily large; the latter is not parsed at all. The 4 MiB+1 config probe read all 4,194,305 bytes and reported the lower-precedence generic `RESOURCE_NONCANONICAL` code rather than `RESOURCE_TOO_LARGE`. This contradicts the RFC requirement that every external path be size-bounded before model construction and creates a local memory-exhaustion seam.

Required remediation: use regular-file precheck plus bounded streaming/read of at most resource-limit+1 for every external resource, handle concurrent growth/shrink safely, and preserve the closed `RESOURCE_TOO_LARGE`, UTF-8, canonical, schema, digest, and manifest precedence/mapping.

### F-04 — HIGH — required sink-failure and backpressure state machine is absent

All `OSError`/`BrokenPipeError` failures collapse to `OUTPUT_WRITE_FAILED` at `GAMEPLAY_WRITE`, irrespective of open, flush, fsync, replace, diagnostic stage, or broken-pipe position. The two broken-pipe branches are observably wrong. Parent directories are never fsynced after replacement. Interactive gameplay writes directly from the simulation loop to the sink; there is no 1,024-record bounded queue, monotonic two-second no-progress timeout, or `OUTPUT_BACKPRESSURE_TIMEOUT`. A slow or wedged sink can freeze interactive execution indefinitely, and failure telemetry cannot distinguish the mandated cleanup stages.

Required remediation: implement stage-aware output exceptions for open/write/flush/file-fsync/replace/parent-fsync; implement both frozen broken-pipe branches; fsync each parent after replacement with only the specified EINVAL/ENOTSUP relaxation; implement the bounded interactive queue and two-second monotonic timeout; verify exact temp cleanup and ordered two-output behavior under injected disk-full/permission/short-write/flush/fsync/replace faults.

### F-05 — MEDIUM — filesystem identity and symlink-race defenses are incomplete

`_validate_paths()` compares `Path.resolve()` values only. It does not perform the RFC-required `os.path.samefile` or device/inode comparison for existing paths, so hardlink input/output aliases and output/output aliases pass validation. Validation uses resolved targets but `_AtomicSink` later opens the original lexical parent, leaving a parent-symlink substitution window between validation and temp creation/replace. Input regularity is likewise a follow-symlink check followed by a separate open. These are local race/alias integrity gaps even where replacement of one hardlink name does not mutate the other link's inode.

Required remediation: compare existing objects by stable device/inode identity, reject every input/output and output/output alias, pin or safely reopen validated parent directories, and add hardlink plus parent-symlink swap probes.

### F-06 — PASS — canonical trace rejection and 64 MiB boundary are correctly ordered in the inspected seams

`_trace_input()` performs the exact production constant `67,108,864`, reads at most `L+1`, and the parser applies raw-size precedence before BOM, CRLF, UTF-8, JSON, duplicate-key, canonical-form, and stream checks. Targeted probes reproduced the required code/index behavior, and the parser rejects floats/constants, duplicate keys, noncanonical key order/escapes, missing final LF, and semantic order violations. Residual concern: concurrent file mutation is not snapshot-pinned, but no direct precedence bypass was reproduced in this audit.

### F-07 — PASS — stderr is structurally sanitized and does not echo untrusted paths or bytes

The public exception owner emits a fixed five-field UTF-8/LF JSON object from closed enums; reviewed branches do not include raw exception messages, input records, environment data, or paths. `_write_error()` suppresses secondary stderr failures. The blocking issue is incorrect code/stage selection in F-03/F-04, not disclosure.

### F-08 — PASS — headless execution remains Pygame-independent and offline

The CPython 3.12.10 `-S` probe completed an accepted headless replay without importing Pygame. `cli.py` imports `.app` lazily only in interactive mode; standard-library headless modules contain no Pygame dependency. Production search found no network, subprocess download, dynamic code execution, pickle, shell, telemetry, or personal-data persistence. Filesystem writes are limited to explicitly requested output destinations and sibling temporary files, subject to the blocking integrity defects above.

## Competing Hypotheses

### H1 — Candidate is release-safe because all 60 tests pass

Falsified. The suite does not execute the frozen hardlink, no-clobber race, manifest rejection, stage-specific output, broken-pipe, parent-fsync, or interactive-backpressure oracles. Direct probes reproduce multiple HIGH failures while all 60 tests remain green.

### H2 — Defects are documentation-only because the game is local

Falsified. Local untrusted files can cause unbounded allocation; concurrent local target creation is overwritten despite no-clobber; an invalid claimed release manifest is accepted; and a slow output sink can wedge the interactive loop. These are executable integrity/availability defects at explicit RFC trust boundaries.

### H3 — Core trace and headless isolation are sound but the admission/output envelope is incomplete

Supported. Canonical trace precedence, duplicate-key/UTF-8/CRLF handling, L+1 bounded trace reads, sanitization shape, offline scope, and Pygame isolation passed. The blocking failures cluster in resource identity, external-resource admission, filesystem replacement, and sink lifecycle/backpressure.

## Review Verdict

**BLOCKER / contradicts at CL3.** The frozen candidate must not ship or receive a PASS merge gate while F-01 through F-04 remain HIGH and F-05 remains unresolved. The deterministic simulation core may continue to be evaluated independently, but candidate certification requires a coder repair against the same active RFC-003 plus ADR-002 controls, a new frozen head tree, complete fault-oracle tests, and fresh independent specialist/Guardian review. This Evidence is draft and must not be activated without explicit user approval.

## Residual Risks and Retest Scope

- Re-run all 60 current tests under CPython 3.12.10 and add the complete frozen output path/fault matrices as executable tests.
- Exercise real filesystem hardlinks, direct symlinks, parent symlink swaps, concurrent no-overwrite creation, permission errors, short writes, disk-full simulation, file/parent fsync failures, and diagnostic-after-gameplay failure ordering.
- Validate exact source and clean-wheel resources, release/assets/licenses/fixture manifests, schema digests, CandidateIdentity, runtime lock, and requested external-resource substitution before `initial_state` or any output.
- Retain the passing trace parser, sanitization, offline/privacy, and Pygame-isolation properties while repairing the envelope.

## Congruence Level Justification

CL3 is warranted because the review is bound to exact active artifact revisions and exact base/head trees, inspected the complete relevant production seams and frozen fault/path fixtures, ran the full current test suite under normative CPython 3.12.10, and directly reproduced the manifest bypass, hardlink acceptance, no-clobber overwrite, broken-pipe mismatch, oversized-resource precedence, canonical trace precedence, and no-Pygame headless behavior. Findings are candidate-executable and falsifiable rather than inferred from future implementation.


