---
depth: standard
id: ADR-002
kind: adr
links:
- target: PRD-001
  relation: based_on
- target: RFC-003
  relation: refines
status: active
title: Capture pending child velocity and freeze canonical trace byte limit
---

# ADR-002: Capture Pending Child Velocity and Freeze Canonical Trace Byte Limit

## Document Control

- Status: draft; depth: Standard.
- Role: Role D architecture divergence record, authored independently of the coder and verifier.
- Build context: active PRD-001 and active RFC-003; pipeline is already unlocked for RFC-003.
- Scope: two coder-discovered contract gaps only. This ADR does not activate itself, authorize source or test mutation, certify implementation, or change the pipeline.

## Context

PRD-001 requires every triggered child release to survive later removal or culling of its aircraft parent. It also requires a Bomb to inherit the Bomber's horizontal velocity. RFC-003 makes the pending release the sole immutable carrier across the phase-4 trigger and the phase-3 attempt on the next tick, but its exact `PendingRelease` record and canonical snapshot schema carry only parent, child kind, trigger position, and attempt tick. The current Wave-2 implementation therefore looks up a live Bomber in phase 3 and falls back to horizontal velocity zero if it has already been removed. That fallback contradicts PRD-001 and makes the child result depend on parent liveness after the trigger.

RFC-003 separately defines `TRACE_SIZE_LIMIT` precedence for an `(L+1)`th raw input byte but never freezes the production value of `L` or its ownership. Wave 2 currently uses `64 * 1024 * 1024`. Leaving the value as a coder choice permits two otherwise conforming candidates to accept different trace bytes and report different first failures.

## C4 L1 — System Context

```mermaid
flowchart LR
    Player["Local player"] -->|"Keyboard play and UI"| System["Operation Skyshield system"]
    Tester["Local tester / replay operator"] -->|"Canonical trace and CLI invocation"| System
    System -->|"800x600 rendering and event polling"| OS["Host OS and SDL/Pygame"]
    System -->|"Gameplay JSONL, snapshot and diagnostics"| Tester
```

Operation Skyshield remains one local, offline system. D3 bounds the tester-supplied canonical trace before decoding. D1 changes only the deterministic internal state carried from a phase-4 aircraft trigger to the next-tick phase-3 child attempt and its canonical snapshot; it does not add an external actor, service, network flow, or persisted user-data boundary.

## C4 L2 — Container Diagram

```mermaid
flowchart LR
    Player["Local player"] --> UI["Operation Skyshield Python executable\nCLI + interactive Pygame adapter"]
    Tester["Local tester"] -->|"trace-v1 file and exact CLI grammar"| Admission["Trace admission inside executable\ncli.py + input_trace.py\nD3: L = 67108864 raw bytes"]
    Store["Canonical packaged resource store\nconfig, directions, schemas, fixtures, manifests"] -->|"validated immutable bytes"| Admission
    Admission -->|"validated TickCommand groups"| Core["Deterministic core inside executable\nmodel.py + simulation.py"]
    UI -->|"normalized TickCommand groups"| Core
    Core -->|"D1: PendingRelease captures child_vel_x_q"| Core
    Core -->|"GameState, events, canonical snapshot"| Snapshot["Canonical output inside executable\nevents/snapshot writer"]
    Store -->|"snapshot-v1 + events-v1 schemas and manifest digests"| Snapshot
    Snapshot -->|"gameplay JSONL / snapshot"| Tester
    UI <--> |"window, keyboard, clock"| OS["Host OS and SDL/Pygame"]
```

The deployable boundary remains a single Python executable plus its read-only canonical resource store. D3's trace-admission flow is owned by `cli.py` and `input_trace.py` before any model construction. D1's core flow is owned by `model.py` and `simulation.py`; the captured value then appears in the canonical snapshot flow and in both amended packaged snapshot-v1 and events-v1 resources because the event schema embeds the snapshot object in its snapshot branch. OS/SDL remains interactive-adapter-only and is not imported by the headless trace path.


## Decision Drivers

- Preserve PRD-001's one-shot, parent-independent next-tick release semantics.
- Make Bomb velocity deterministic without consulting a live or historical entity table.
- Keep the repair minimal and integer-only.
- Preserve existing phase order, RNG order, cap order, release event vocabulary, and pending-release ordering.
- Bound untrusted trace input before decoding without changing the frozen public CLI grammar or gameplay configuration schema.
- Make all canonical byte changes explicit and independently re-frozen before implementation can be audited.

## Decision

### D1 — PendingRelease captures exact horizontal child velocity at trigger

Extend the immutable value type to the exact logical shape:

~~~text
PendingRelease(parent_seq:int,child_kind:ChildKind,
               child_vel_x_q:int,
               trigger_x_q:int,trigger_y_q:int,attempt_tick:int)
~~~

`child_vel_x_q` is a signed Q16 integer in the same I64 domain as every velocity component. It is captured atomically in phase 4 when the pending record is created:

- for `ChildKind.BOMB`, it is exactly the triggering Bomber's `vel.x_q` after that tick's movement calculation; horizontal Bomber velocity is constant, so this is also the inherited horizontal velocity required by PRD-001;
- for `ChildKind.PARACHUTIST`, it is exactly `0`.

Phase 3 constructs an admitted Bomb with velocity `VecQ(item.child_vel_x_q, 0)`. It constructs an admitted Parachutist with `VecQ(item.child_vel_x_q, config.spawn.body_free_fall_q_per_tick)`. Phase 3 must not search the current entity tuple, retain a parent object, reconstruct velocity from direction or difficulty, or use a zero fallback. Parent presence, projectile removal, and phase-8 culling after the trigger cannot affect admission, child position, child velocity, denial counters, events, or RNG.

The pending tuple remains sorted only by `(attempt_tick,parent_seq,child_kind)`; the new velocity is data, not a tie-breaker. Cap checks, global-before-subtype precedence, one attempt, zero RNG on admission or denial, parent `Spent` update when the parent remains live, and all event ordering are unchanged. The non-snapshot event vocabulary and ordering are unchanged. `child_spawned.payload.vel` exposes the captured horizontal component when a Bomb is admitted.

### D2 — Canonical snapshot/events schema repair

Canonical pending-release JSON objects gain one required integer member. Their exact lexicographic key order becomes:

~~~text
attempt_tick,child_kind,child_vel_x_q,parent_seq,trigger_x_q,trigger_y_q
~~~

The exact amended RFC Appendix A schemafreeze generator must add `"child_vel_x_q": I64` to the logical `pending` object and otherwise preserve the generator source and canonical encoder rules. `snapshot_of` and phase-10 snapshot projection must copy the captured value exactly. No nullable value, default, compatibility omission, or runtime normalization is permitted.

This logical edit changes **both** canonical schema documents:

- `snapshot-v1.json`, because `snapshot.properties.pending_releases.items` is the amended `pending` object;
- `events-v1.json`, because Appendix A passes that complete `snapshot` schema object into the `snapshot` event branch through `ev("snapshot", [0,10], snapshot)`.

Therefore D2 is an intentional RFC-003 divergence and an incompatible pre-release re-freeze of both snapshot-v1 and events-v1. The selected migration remains an in-place unreleased v1 re-freeze rather than dual readers or public v2, but it must be one atomic cascade:

1. A fresh independent non-coder oracle amends the exact Appendix A generator and recomputes authoritative byte lengths, bytes, and SHA-256 digests for both `snapshot-v1.json` and `events-v1.json` under the normative CPython runtime.
2. The candidate replaces both packaged schema resources and both independently frozen fixture/oracle schema copies byte-for-byte.
3. Every snapshot-schema and event-schema row/digest in fixture, release, acceptance, candidate, diagnostic, and run manifests is updated consistently.
4. `CandidateIdentity.snapshot_schema_digest` and `CandidateIdentity.event_schema_digest` both bind the new digests; no mixed old/new tuple is admissible.
5. Every pending-containing canonical snapshot, snapshot event, gameplay JSONL, full replay, and related digest fixture is independently refreshed. A snapshot event with a non-empty pending array changes because its embedded snapshot payload gains `child_vel_x_q`, even though non-snapshot event vocabulary and ordering do not change.
6. Source/editable and clean-wheel resource parity is re-proved for both packaged schemas, fixture copies, and all affected manifests/fixtures.
7. All candidate or Prove evidence bound to the old snapshot-schema digest, old event-schema digest, old fixture manifest, or affected gameplay/replay digest is invalidated and must not certify the repaired candidate.

Old in-memory `PendingRelease` values and old serialized pending-release snapshots/events are not accepted or silently defaulted. There is no persisted user data and therefore no runtime data migration. A clean candidate build must consume only the re-frozen code, schemas, fixtures, manifests, and identities as one unit.

### D3 — Trace raw-byte ceiling is exactly 67,108,864 bytes

The canonical production trace raw-byte limit `L` is exactly integer `67108864` bytes (`64 * 1024 * 1024`, 64 MiB). This value is both the production default and the hard production maximum.

Ownership is split without adding a public choice:

- `input_trace.py` owns the named standard-library constant and performs the raw-size gate before BOM, UTF-8, CRLF, blank-line, JSON, canonical-form, schema, and stream-semantic validation;
- `cli.py` owns opening/reading the trace, passing the exact production limit, mapping `TRACE_SIZE_LIMIT` to the already frozen sanitized stderr record, and returning the already frozen validation exit status;
- `config-v1.json` does not own this value because it is an input-admission/resource-safety limit, not gameplay balance;
- the public CLI adds no `--trace-max-bytes` option, environment override, stdin mode, or locale-dependent size syntax.

An injectable `maximum_bytes` argument may remain a private/unit-test seam for small boundary vectors, but production dispatch must always use `67108864`; neither packaged config nor an external config can lower or raise it. The existing RFC-003 precedence and record-index rule for the `(L+1)`th byte is unchanged and now uses this exact `L`.

64 MiB is accepted as safe for the MVP because the parser already bounds tick and session domains, the application is local-only, and rejection occurs on raw bytes before decoding or constructing model records. Implementations should stream or read at most `L+1` bytes to establish the boundary; they need not allocate an unbounded file. A regular-file size precheck may reject a known size greater than `L`, but record-index correctness still requires counting LF bytes in exactly the first `L` bytes and must not decode the over-limit byte.

## Required Migration and Tests

Before Green or audit, a fresh independent oracle must amend the exact Appendix A generator and re-freeze both snapshot-v1 and events-v1 plus every affected fixture/manifest byte. EVID-049 is revision-stale and its snapshot-only oracle is mechanically incomplete; it cannot unlock implementation or audit until a new oracle bound to this ADR revision recomputes events-v1 as well. Coder tests consume the fresh external bytes and may not generate expected values.

Mandatory tests are:

1. A Bomber triggers a release, is removed by a projectile later in that same tick, and the next-tick admitted Bomb has exactly the captured nonzero signed `vel.x_q` for both travel directions.
2. The same trigger followed by phase-8 parent culling yields the identical admitted Bomb velocity and canonical child-spawn event.
3. Parent-live and parent-absent variants with otherwise identical pending records produce identical child state/events; no entity lookup controls velocity.
4. Global-cap and bomb-subtype-cap denials preserve the captured value in the prior pending snapshot, consume zero RNG, create no child, and still perform exactly one attempt.
5. Parachutist pending records serialize `child_vel_x_q:0` and retain the configured vertical free-fall velocity on admission.
6. Exact pending/snapshot JSONL key order; amended snapshot-v1 and events-v1 generator outputs, bytes, lengths, and digests; packaged and fixture-copy equality; fixture/release/candidate manifest rows; both CandidateIdentity schema digests; source/wheel resource parity; and evidence invalidation are golden-tested. Pending-containing snapshot-event/gameplay/replay fixtures must match fresh independent bytes.
7. Raw traces of exactly `67108864` bytes pass the size gate and continue to the next applicable validator; `67108865` bytes fail first with `TRACE_SIZE_LIMIT` and the RFC-defined LF-derived record index.
8. BOM, CRLF, invalid UTF-8, blank line, JSON, and semantic errors placed after the limit lose to `TRACE_SIZE_LIMIT`; the over-limit byte is never decoded.
9. CLI/config grammar tests prove there is no public override and external gameplay config cannot alter the limit; production CLI passes exactly `67108864`.
10. A sparse or declared oversized regular file is handled without unbounded allocation while preserving the exact error code, index, and no-output-before-validation rule.

## Alternatives Considered

| Alternative | Verdict | Reason |
|---|---|---|
| Look up the live parent in phase 3 and fall back to zero | Rejected | Directly contradicts PRD-001 and depends on post-trigger parent liveness |
| Recompute speed from parent direction and current difficulty | Rejected | Loses the exact captured parent velocity and couples a child to later state/config semantics |
| Retain the full parent entity in PendingRelease | Rejected | Enlarges ownership and serialization unnecessarily and risks duplicate mutable/history semantics |
| Capture a full `VecQ` child velocity | Rejected for MVP | Correct but larger than necessary; vertical child velocity is already exact by child kind/config |
| Capture only `child_vel_x_q` | Selected | Minimal sufficient immutable fact for both children and exact Bomb inheritance |
| Make trace limit configurable in config-v1 | Rejected | Changes gameplay config/schema/candidate surface for a CLI admission concern |
| Add a CLI size flag | Rejected | Expands the exact public grammar and permits candidate-dependent acceptance |
| Use decimal 64 MB (`64000000`) | Rejected | Current implementation and common binary resource accounting use 64 MiB; exact bytes must be unambiguous |
| No trace byte limit | Rejected | Allows unbounded untrusted input and leaves `TRACE_SIZE_LIMIT` semantically incomplete |

## Consequences

### Positive

- Bomb creation remains correct after any legal post-trigger parent removal.
- Phase-3 release processing is a pure function of immutable state/config, not entity history.
- One exact resource boundary makes rejection deterministic across candidates.
- Public CLI and config bytes remain unchanged by the trace-limit decision.

### Negative

- Snapshot-v1, events-v1, and all pending-containing snapshot-event/gameplay/replay bytes must be re-frozen before release.
- Both schema digests, packaged/fixture copies, manifest rows, and CandidateIdentity members change as one candidate tuple.
- Existing candidate and fixture evidence bound to either old schema digest, old manifest, or affected gameplay/replay digest cannot certify the repaired candidate.
- The parser/CLI must avoid reading arbitrarily beyond the 64 MiB boundary merely to reject input.

## Invariants and Admissibility

- Every triggered pending release contains all data needed for its one next-tick attempt even if the parent no longer exists.
- No child release attempt consumes gameplay RNG.
- `child_vel_x_q` is captured once, immutable, required, I64, and canonically serialized.
- No old snapshot is silently upgraded and no missing velocity defaults to zero.
- The exact production trace limit is `67108864`; no user, config, environment, locale, or platform override exists.
- Raw-size failure precedes all byte decoding and record validation exactly as RFC-003 already specifies.
- This draft is not permission to implement a contract that conflicts with active RFC-003.

## Rollback

Before release, withdraw any candidate mixing old snapshot-v1 or events-v1 schemas/fixtures/digests with the extended model. Restore the complete last internally consistent code, both packaged and fixture schema copies, pending-containing gameplay/event/replay fixtures, fixture/release/candidate manifests, and CandidateIdentity tuple; verify every raw digest and rerun all Wave-1/2 goldens plus source/wheel parity. There is no service or user-data rollback. After release, any further serialized-state change requires an explicit schema version and migration policy rather than another in-place v1 re-freeze.

## Authorization and Next Action

The coder may not implement either decision while this ADR remains draft. D1 conflicts with RFC-003's exact `PendingRelease`, snapshot-v1, and embedded events-v1 byte contracts; D3 closes a coder-choice semantic that RFC-003 claims is fully resolved. Draft recording satisfies the requirement to surface divergence before audit but does not override an active contract. A guarded activation that explicitly establishes ADR-002 as the controlling refinement, or an activated successor RFC incorporating these decisions and independently re-frozen oracle bytes, is required before source/test mutation. The independent verifier and Guardian must then review the repaired candidate; the Role D author does not certify it.

## Preconditions

- [ ] ADR-002 or a successor RFC containing the same exact decisions is guarded and active.
- [ ] A fresh non-coder independently derives the exact amended Appendix A generator, both amended schema bytes/digests, affected fixtures, both schema manifest rows, and candidate identity digests; stale snapshot-only EVID-049 is not used as an unlock.
- [ ] The candidate tuple is withdrawn until its schema/fixture/candidate identity is internally consistent.
- [ ] The coder receives file ownership and exact Red tests without permission to edit planning artifacts or oracle expectations.

## Postconditions

- [ ] Every admitted Bomb uses the phase-4-captured horizontal velocity regardless of parent liveness.
- [ ] Canonical pending serialization plus snapshot-v1 and embedded events-v1 schemas require `child_vel_x_q` and match fresh independent goldens.
- [ ] Production trace admission uses exactly `67108864` bytes with no public override and preserves frozen error precedence.
- [ ] All affected unit, golden, resource, wheel-parity, and candidate-identity tests pass under independent review.
- [ ] Audit records this ADR as an intentional, governed RFC-003 divergence rather than silent implementation drift.

## Affected Files

- `src/operation_skyshield/model.py`
- `src/operation_skyshield/simulation.py`
- `src/operation_skyshield/input_trace.py`
- `src/operation_skyshield/cli.py` and/or its bounded trace-read seam
- `src/operation_skyshield/resources/schemas/snapshot-v1.json` and `src/operation_skyshield/resources/schemas/events-v1.json`
- both schema fixture/oracle copies under `resources/fixtures/schemas/`
- affected pending-release snapshots, snapshot events, gameplay/event/replay fixtures and fixture/release/acceptance/candidate/diagnostic/run manifests
- CandidateIdentity construction and both `snapshot_schema_digest` / `event_schema_digest` bindings
- mirrored model, simulation, snapshot, events, trace-limit, CLI, packaging, source/wheel-parity, manifest, candidate-identity, and resource-digest tests

No production module is added and all other RFC-003 architecture decisions remain unchanged.





