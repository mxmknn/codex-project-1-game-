---
depth: standard
id: EVID-056
kind: evidence
last_modified_at: 2026-08-03T20:33:20.970656+00:00
last_modified_by: codex-mcp-client/0.146.0-alpha.9.2
links:
- target: RFC-003
  relation: informs
status: draft
title: Independent final architect review — RFC-003 plus ADR-002 frozen candidate
---

# EVID-056: Independent Final Architect Review — RFC-003 plus ADR-002 Frozen Candidate

## Structured Fields

evidence_type: independent_architecture_candidate_audit
verdict: contradicts
congruence_level: 3
confidence: 0.998
parent_id: RFC-003

## Evidence Identity and Frozen Scope

reviewer_role: architect-reviewer
reviewer_identity: architect-reviewer/skyshield-final-20260803-b
generator_identity: forgeplan_coder/operation-skyshield-candidate-20260803
review_verdict: BLOCKER
target_artifact_id: RFC-003
target_artifact_status: active
target_artifact_updated_at: 2026-08-02T11:22:22.597423+00:00
controlling_refinement_id: ADR-002
controlling_refinement_status: active
controlling_refinement_updated_at: 2026-08-03T20:09:55.988587+00:00
base_tree: 4b825dc642cb6eb9a060e54bf8d69288fbee4904
head_tree: 891d8d011263ba5c7be1c325bae274d8e08c5688
frozen_diff_nonempty: true
candidate_release_gate: blocked

This is a physically read-only architecture review of the exact frozen tree and controlling artifacts. The reviewer is distinct from the coder, ADR Role D author, security reviewer, code reviewer, tester, and Guardian identities. Product source, tests, resources, Git state, artifact lifecycle state, and pipeline state were not changed. The sole intended repository mutation is this new draft Evidence, auto-linked with `informs → RFC-003`. EVID-053 was treated only as an untrusted lead; every architectural fact cited below was re-read from the frozen tree or reproduced by a command.

## Measurement and Exact Commands/Results

- `forgeplan health` reported 61 artifacts before this Evidence; RFC-003 was active/standard at `updated_at=2026-08-02T11:22:22.597423+00:00`; ADR-002 was active/standard at `updated_at=2026-08-03T20:09:55.988587+00:00`.
- `git cat-file -t 891d8d011263ba5c7be1c325bae274d8e08c5688` returned `tree`. `git diff --shortstat BASE HEAD` returned `208 files changed, 15049 insertions(+)`; the claimed change is non-empty.
- Frozen-tree inventory returned exactly 15 production Python modules: `__main__,app,cli,collision,config,diagnostics,events,fixed,headless,input_pygame,input_trace,model,render,rng,simulation`.
- Static import search `rg -n '^(from \\.|import pygame|from pygame)' src/operation_skyshield/*.py` found the only Pygame import at `app.py:41`, inside `run_app`. Core/headless imports terminate in stdlib modules plus `fixed/model/rng/collision/config/events/simulation/input_trace/headless/diagnostics`; `cli.py` imports `.app` lazily only in interactive dispatch.
- Normative test command `DYLD_FRAMEWORK_PATH=/tmp/operation-skyshield-python-3.12.10/isolated/Library/Frameworks /private/tmp/operation-skyshield-wave1-venv/bin/pytest -q` ran under Python 3.12.10 and returned `60 passed in 2.23s`.
- A clean `-S`, `PYTHONPATH=src` headless invocation supplied `fixtures/traces/reject-json-invalid.jsonl` as `--release-manifest` and the accepted START-exit trace as input. Result: `rc 0 stdout_bytes 815 stderr_bytes 0 pygame False`. Thus an invalid claimed release manifest is accepted and does not bind the run.
- A clean wheel built from `git archive HEAD_TREE` with pinned local build tooling. Inventory returned `python_modules 15`, `resource_files 92`, `special []`, and dist-info RECORD present. A byte comparison returned `source_resources 92 wheel_resources 92 same_names True byte_mismatches []`. The wheel faithfully copies every resource that exists, but the required release/assets/licenses/lock resources do not exist.
- Frozen `cli.py` inspection showed `_regular_input() -> Path.read_bytes()`; `--release-manifest` only calls `_regular_input()` and discards the result; `validate_schema_resources()` and `validate_fixture_manifest()` have no production call site.
- Frozen output-path inspection showed only `Path.resolve()` equality, no `samefile`/device-inode identity, and `_AtomicSink.commit()` performs `target.exists()` followed by unconditional `os.replace()`. It fsyncs the file but not the parent directory.
- Source search found no bounded output queue, queue capacity 1024, two-second no-progress timeout, stage-specific sink state machine, runtime release/assets/license manifest admission, or requirements lock. Interactive `app.publish()` calls the sink synchronously in the simulation/render loop.

## Findings

### A-01 — HIGH — Release candidate admission and artifact-store boundary are not implemented

RFC-003 defines one executable plus a read-only canonical artifact store that remains untrusted until complete validation. The candidate instead ships only the fixture manifest family. It has no packaged `manifests/release-v1.json`, `manifests/assets-v1.json`, licenses directory/manifest, `requirements.lock`, or immutable runtime/build record. The explicit `--release-manifest` input is read and discarded; malformed bytes return success and normal deterministic gameplay. Packaged schema and fixture validators are test-only. `CandidateIdentity` is projected from compile-time constants and defaults such as `development-unreleased`, zero build digest, and `uncommitted`, not from an admitted release tuple.

Architectural consequence: callers cannot establish which config, directions, schemas, fixture manifest, assets/licenses, lock, Python/Pygame/SDL baseline, build digest, or Evidence set was admitted. Source/wheel parity of the 92 present files is real but cannot substitute for the missing trust root. Rollback cannot restore or prove a complete last-known-good candidate tuple.

Required remediation: add the frozen release/assets/licenses/lock family; implement one fail-closed candidate-admission component before `initial_state`, sink creation, or output; canonical-size/schema/digest-validate packaged and selected external resources; bind the resulting immutable tuple into `CandidateIdentity`; prove clean editable/wheel parity and candidate identity from that tuple.

### A-02 — HIGH — Output adapter does not implement the RFC operability and failure architecture

The synchronous sink in `cli.py` is substantially smaller than the frozen output state machine. Interactive simulation calls the file/stdout sink inline with no 1,024-record queue, drain policy, monotonic two-second no-progress timeout, or backpressure telemetry. Every `OSError`/BrokenPipe path collapses to `OUTPUT_WRITE_FAILED/GAMEPLAY_WRITE`; open, flush, file fsync, replace, parent fsync, diagnostic stage, and the two BrokenPipe branches are not modeled. Parent directories are not fsynced. This makes slow output capable of freezing interactive simulation/render indefinitely and prevents deterministic, stage-correct recovery/diagnosis.

Required remediation: isolate output as an adapter-owned staged writer; implement complete-record sequential writes, the bounded interactive queue and timeout, stage-specific closed errors, both BrokenPipe outcomes, file and parent fsync policy, ordered gameplay/diagnostic replacement, exact cleanup, and injectable fault seams matching the frozen matrix.

### A-03 — HIGH — Atomic replacement and path identity violate the rollback/no-clobber boundary

Without `--overwrite`, `_AtomicSink.commit()` uses a check-then-`os.replace` sequence. A target created after the check can be overwritten, so the architecture cannot guarantee “race-created target unchanged.” Path validation compares resolved strings only and omits required `os.path.samefile` or device/inode checks, allowing hardlink aliases. Validation and later open/replace use separated pathname resolution, leaving a parent-symlink substitution seam.

Architectural consequence: the advertised no-clobber/rollback contract is false at the filesystem boundary; unrelated user bytes can be replaced while the process reports the generic output failure model.

Required remediation: use an OS-backed no-replace primitive or verified exclusive-link/rename protocol, compare existing objects by device/inode identity, pin validated parent directories across temp creation/replacement, and execute hardlink, symlink-swap, and race-created-target fault oracles.

### A-04 — MEDIUM — Performance acceptance and operational observability are incomplete

The deterministic core has bounded entities and the CLI headless path streams when a sink is supplied, but no frozen 72,000-tick memory stress, saturated performance distribution, ten-minute interactive measurement, queue saturation, or manifest-bound benchmark result exists in the candidate tests. Diagnostic projection hard-codes zero backpressure/error data and does not derive a release identity. Green unit tests therefore do not demonstrate the RFC performance or operational budgets.

Required remediation: after A-01/A-02, add the frozen headless RSS/latency and interactive saturation protocols, bind measurements to the admitted candidate tuple, and publish queue/backpressure/failure diagnostics without allowing them into canonical gameplay bytes.

### A-05 — PASS — Exact module count and core/adapter dependency direction are preserved

The frozen tree contains exactly 15 production modules. `simulation.py` remains the single deterministic orchestrator shared by `headless.py` and `app.py`; model/fixed/rng/collision/event layers do not import Pygame. The only Pygame import is lazy inside interactive `run_app`; the independently executed headless path completed with no Pygame module loaded. No additional service/container or network dependency was introduced.

### A-06 — PASS — Deterministic output ownership is clean inside the gameplay core

Both adapters encode the same immutable `GameEvent` stream through `events.encode_event`; diagnostics are projected separately and do not feed back into `GameState`, simulation phases, RNG, or gameplay encoding. Headless CLI supplies a streaming sink, so it does not retain the full gameplay stream in the normal process path. The 60-test suite and exact resource fixture comparisons support this internal boundary. The release admission and output-envelope defects above remain external blockers.

### A-07 — PASS WITH RESIDUAL — Packaging mechanism preserves present bytes

The setuptools package-data rule includes all resources, and the clean wheel reproduced exactly 15 modules and 92 resource files with identical names and bytes. This validates the packaging mechanism for existing content. It does not validate release completeness because required manifest/license/lock families are absent, nor does it prove installed-candidate admission.

## Competing Hypotheses

### H1 — Exact 15-module layering plus 60 passing tests is sufficient for release PASS

Falsified. Those checks validate core organization and current test coverage but do not create or admit the required release trust root, prevent filesystem clobber races, or implement output backpressure/failure semantics.

### H2 — Source/wheel byte parity means packaging is complete

Falsified. The wheel is byte-identical for all 92 present resources, yet both inventories lack the normative release/assets/licenses/lock family. Parity faithfully reproduces an incomplete artifact store.

### H3 — The deterministic core is architecturally sound while release and output adapters remain incomplete

Supported. Core module direction, shared simulation, Pygame isolation, immutable event encoding, and present-resource parity pass. All blocking failures cluster at candidate admission, filesystem/output ownership, operability, and rollback identity.

## Review Verdict

**BLOCKER / contradicts at CL3.** The frozen candidate must not receive a merge/release PASS while A-01 through A-03 remain HIGH. The repair can preserve the 15-module constraint by keeping candidate admission/resource validation in `config.py/cli.py/diagnostics.py` and output lifecycle in `cli.py/app.py`; no new production module is required. After coder repair, freeze a new head tree and repeat architect, security, code, tester, and Guardian review. This Evidence remains draft and must not be activated without explicit user approval.

## Remediation Grouping

1. **Candidate trust root:** release-v1, assets-v1, licenses, requirements lock, immutable CandidateIdentity, fail-closed admission, editable/wheel proof.
2. **Output operability:** bounded queue/backpressure timeout, stage-specific failure owner, BrokenPipe branches, parent fsync, ordered two-output cleanup.
3. **Filesystem integrity:** samefile/device-inode alias rejection, pinned parents, atomic no-clobber replacement, race/symlink/hardlink probes.
4. **Prove after repair:** normative tests, frozen fault matrix, performance/RSS/saturation measurements, candidate-bound diagnostics and rollback drill.

## Residual Risks and Retest Scope

- Re-run all current tests under CPython 3.12.10 and add every frozen path/output fault oracle.
- Build and install a clean wheel with `--no-deps`; compare all resource names/bytes/digests and headless output to editable mode.
- Run Pygame-blocked import-only and headless subprocess proofs.
- Run release-manifest corruption/substitution, schema/fixture corruption, candidate-identity mismatch, and missing-license/lock rejection before any output.
- Run no-clobber race, hardlink alias, parent-symlink swap, disk-full, short-write, flush/fsync/replace/parent-fsync, BrokenPipe, diagnostic-after-gameplay, and queue timeout tests.
- Run the frozen headless and interactive performance protocols against one admitted immutable candidate.

## Congruence Level Justification

CL3 is warranted because the review is bound to exact active artifact revisions and exact base/head trees, inspects the complete 15-module and packaged-resource boundary, independently builds and inventories a clean wheel, runs the normative test suite and a Pygame-free headless process, directly reproduces invalid release-manifest acceptance, and traces the exact frozen candidate-admission/output paths. Findings are executable and falsifiable rather than inferred from EVID-053.

