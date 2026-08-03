---
depth: standard
id: EVID-036
kind: evidence
last_modified_at: 2026-08-02T10:15:51.372058+00:00
last_modified_by: codex-mcp-client/0.146.0-alpha.9.2
links:
- target: RFC-002
  relation: informs
status: active
title: Independent Phase-0 ADI rerun — RFC-002 record-index closure
---

# EVID-036: Independent Phase-0 ADI Rerun — RFC-002 Record-Index Closure

## Structured Fields

evidence_type: independent_falsification
verdict: supports
congruence_level: 3
confidence: 0.99
parent_id: RFC-002

## Evidence Identity

reviewer_identity: phase0-adi/20260802-c
reviewer_role: independent ForgePlan Role B evidence gatherer and falsification reviewer
generator_identity: forgeplan_creator/rfc002_phase0_repair
analysis_mode: fresh_revision_bound_ADI_exact_byte_and_boundary_reproduction
target_artifact_id: RFC-002
target_artifact_status: draft
target_artifact_depth: standard
target_updated_at: 2026-08-02T10:12:54.361361+00:00
parent_prd_id: PRD-001
parent_prd_status: active
parent_prd_updated_at: 2026-08-01T22:32:40.828745+00:00
review_verdict: PASS
selected_hypothesis: Hypothesis 1 — the revised raw-size and record-index clauses close EVID-034 without disturbing frozen bytes

## Independence and Freeze

This is a fresh read and reproduction against only frozen draft RFC-002 revision 2026-08-02T10:12:54.361361+00:00 and active PRD-001. EVID-034 was used solely as the prior finding to falsify, not as evidence for this PASS. The reviewer did not author RFC-002 and is not the future coder. No RFC, PRD, source, test, pipeline, activation, phase, graph, or score mutation was performed. The only mutation is this new draft Evidence and its automatic informs relation to RFC-002.

The host provides Python 3.14.3 rather than normative CPython 3.12.10. Reproduction used non-persisted standard-library Python, exact source bytes, canonical JSON, base64, and hashlib. This limitation is explicit; no claim of executing CPython 3.12.10 is made.

## ADI Hypotheses

### Hypothesis 1 — Record-index authority is now total

Prediction: TRACE_BLANK_LINE, empty and non-empty TRACE_HEADER_MISSING, and every TRACE_SIZE_LIMIT boundary map to exactly one physical line, with size precedence fixed before decoding and semantic validation.

### Hypothesis 2 — The generator revision and event schema are exact and non-overlapping

Prediction: the final-LF generator source has the declared 9969-byte digest; events-v1 has the declared 24951-byte digest; the two body_state_changed alternatives are disjoint by phase, reason, and target_seq.

### Hypothesis 3 — Unrelated frozen contracts remain unchanged

Prediction: config, fixture-manifest, snapshot, trace, CLI help, manifest rules, and all 63 sanitized error mappings reproduce their prior authoritative lengths, digests, and closed domains.

## Commands and Results

### Target and schema validation

Commands: forgeplan get RFC-002; direct full projection read; forgeplan get PRD-001; forgeplan validate RFC-002; targeted searches for record_index, the three prior error codes, source declarations, schema table, Appendix A, and inherited error text.

Result: RFC-002 remained draft/standard at exactly 2026-08-02T10:12:54.361361+00:00. ForgePlan validation returned PASS with 0 errors and 0 warnings. The leading repair section explicitly supersedes inherited sanitized-error byte authority, so the older inherited summary cannot override the new record-index rule.

### Generator and schema byte reproduction

An inline independent extractor captured the Appendix A python lines and restored their required single final LF, hashed that exact source, executed it in an isolated namespace, decoded every TSV base64 value, recomputed lengths and digests, and canonical-parse/re-encoded each document.

Results:

- schemafreeze-v1 source with exactly one final LF: 9969 bytes; SHA-256 cb8c53dfb5918970c7a9a263dfc918cb1c7956f87f0a8b543431903a331a5cf3
- config-v1.json: 6951 bytes; SHA-256 22e96a738b89c87bf47c1c108a13c7900f48eacfdb1562a5468c6f1696e43c80
- events-v1.json: 24951 bytes; SHA-256 7343916ba3519313793151eaec6a0cdedb06750d0abe16c4480d8ad20b579169
- fixture-manifest-v1.json: 907 bytes; SHA-256 d30fda3f1aa2630784d175c63b312455c6fa5dbe70f8bdbbf9060e7266a651d3
- snapshot-v1.json: 8715 bytes; SHA-256 aacbef7b7c1ddd9c6b1dbe19e1de6dff456f75b93d30eaa55dc33e7d80577049
- trace-v1.json: 992 bytes; SHA-256 7e644bfd6984a43d45fbee4c78d47b64e3fcc2f2de517c62a8154171b372e2ac
- every raw document equaled canonical parse/re-encode bytes and every declared table row matched

The event schema contains 19 alternatives and no duplicate exact branch signature. body_state_changed is the sole repeated type and is disjoint: phase 4 requires CANOPY_OPEN with null target_seq; phase 5 requires CANOPY_HIT with integer target_seq. Thus the new events digest reflects a deterministic correction rather than oneOf overlap.

### Record-index boundary falsification

The revised rule defines the raw-size index as 1 plus the count of LF bytes among the first L accepted bytes when byte L+1 exists, and makes that gate precede BOM, UTF-8, CRLF, blank-line, JSON, canonical, schema, and stream checks. Independent vectors produced:

- mid-line crossing: first L bytes ab, over-limit byte c, LF count 0, index 1
- crossing where byte L+1 is LF: first L bytes a, LF count 0, index 1, naming the current line
- first byte after accepted LF: first L bytes a plus LF, LF count 1, index 2
- third-line mid-line crossing: first L bytes contain two LF bytes, index 3

The over-limit byte is explicitly not decoded, so malformed UTF-8 or CRLF beginning at that byte cannot change precedence. TRACE_BLANK_LINE explicitly names the blank physical line itself. TRACE_HEADER_MISSING explicitly returns 1 for empty input and for non-empty input whose first physical line is not a header. All three prior EVID-034 ambiguities now have one result. Hypothesis 1 passes.

### Closed mappings and preserved contracts

Direct enum parsing again found 9 unique exception classes, 9 unique stages, and 63 unique error codes. An independent category partition mapped all 63 codes with no uncovered value. The existing first-match execution order plus the new raw-size precedence resolves competing validation failures.

The exact CLI help block remains 1091 bytes with SHA-256 0c6f9ad8ab362d896c88ed7a7c1ffa3578cb1305391f674a7f036440c7f341cf and one final LF. Fixture-manifest schema bytes and semantic rules remain unchanged: canonical sorted encoding, strict increasing path order, unique paths/digests, path safety, closed derivation methods, whole-second UTC timestamps, raw referenced-byte digests, and non-recursive manifest digest. Hypothesis 3 passes.

## Findings

1. PASS — EVID-034 record-index blockers are closed. Blank lines, missing headers in both empty and non-empty inputs, and all size-limit boundary positions now have exact indices.

2. PASS — size-limit precedence is executable and removes a new ambiguity source: byte L+1 is existence-tested but not decoded, and TRACE_SIZE_LIMIT wins before every later raw or semantic rejection.

3. PASS — the new exact generator source and events-v1 bytes reproduce the declared 9969/24951 lengths and both declared SHA-256 values.

4. PASS — splitting body_state_changed removes schema overlap: phase/reason/target requirements are mutually exclusive, while the other 17 event types remain unique.

5. PASS — all unrelated frozen schema bytes, CLI help bytes, fixture-manifest authority, enum domains, and error-category mappings remain intact.

6. Residual tooling limitation: the local executable is Python 3.14.3, not normative 3.12.10. Exact source and output digests were nevertheless independently reproduced; the later candidate matrix must still execute the normative runtime as required by RFC-002.

7. No new byte-level or record-index ambiguity was found in the revised clauses. This review does not certify implementation, runtime fixtures, platform results, or Build.

## Result

PASS. Frozen RFC-002 revision 2026-08-02T10:12:54.361361+00:00 resolves the EVID-034 blockers, reproduces the new generator and events schema exactly, preserves all other frozen bytes, and leaves no coder discretion in the reviewed Phase-0 byte/error repair surface.

## Interpretation

This draft Evidence supports RFC-002 at only the exact revision named above. Any RFC updated_at change makes it stale. It does not activate itself or RFC-002, move lifecycle phase, unlock Build, write source/tests, or certify a candidate.

## Congruence Level Justification

Congruence level 3 is warranted because the independent review directly hashed and executed exact source from the frozen target, recomputed every schema/help byte contract, exercised adversarial record-index boundaries, checked event oneOf disjointness and all closed mappings, and remained separate from the RFC generator and future coder.

