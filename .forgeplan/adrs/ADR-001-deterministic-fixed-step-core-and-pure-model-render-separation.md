---
depth: standard
id: ADR-001
kind: adr
last_modified_at: 2026-08-01T22:57:50.280426+00:00
last_modified_by: codex-mcp-client/0.146.0-alpha.9.2
links:
- target: RFC-001
  relation: refines
status: draft
title: Deterministic fixed-step core and pure model-render separation
---

# ADR-001: Deterministic Fixed-Step Lifecycle Core and Pure Adapter Boundary

## Document Control

- Status: draft; depth: Standard.
- Decision context: RFC-001, based on active PRD-001 revision 2026-08-01T22:32:40.828745+00:00.
- Scope: cross-module architecture decision only. No Build authorization, activation, phase/link change, source edit, test edit, or evidence claim.
- This revision resolves EVID-018, EVID-019, EVID-020, EVID-022, EVID-023, EVID-024, and EVID-025 and is normative with RFC-001.

## Context

Operation Skyshield must execute an exact integer 120 Hz simulation, a four-state lifecycle, a single PCG stream, byte-identical trace replay, Pygame interaction, and SDL-free headless proof. The former decision named a PLAYING-only step while application state transitions were split across another function; mixed Pygame and trace parsing in one module; exposed a snapshot containing diagnostics; and did not freeze deep ownership, protocol, clock, packaging, output, or performance semantics. Those gaps let conforming implementations produce different lifecycle and canonical bytes.

The system is one local executable plus a read-only packaged artifact store. Its internal component boundary affects exactly 15 production Python modules. Canonical config, directions, schemas, fixtures, manifests, and licenses are local untrusted inputs until validated.

## Decision Hypotheses

### H1 — One total lifecycle seam

A single pure advance function for START, PLAYING, GAME_OVER, and EXIT will make reset, tick, event, snapshot, and replay behavior identical in interactive and headless modes. Falsify with complete call-table and multi-session vectors.

### H2 — Pure immutable publication

Deeply immutable GameState, GameEvent, and CanonicalSnapshot values with copy-freeze boundaries and no diagnostic fields prevent adapter feedback and alias mutation. Falsify with nested alias attacks and diagnostic mutation parity.

### H3 — One PLAYING orchestrator

simulation.py alone owning all ten phases preserves PRD ordering, immediate removal, RNG call order, child-release behavior, and terminal priority. Falsify with phase fixtures and import/call-graph checks.

### H4 — Dependency-safe input isolation

Separating standard-library input_trace.py from Pygame-only input_pygame.py lets the actual headless program import and run with Pygame absent. Falsify in an isolated subprocess that rejects every pygame import.

### H5 — Independently frozen oracle

If exact constants, schemas, golden bytes, and digests are independently derived before coder Green, the implementation cannot certify itself. Falsify by fixture provenance and revision ordering.

### H6 — Integer clock normalization

A monotonic_ns epoch converted to integer nanoseconds-times-120, with explicit clamp and tie rules, makes live command assignment deterministic and trace-replayable. Falsify with fake-clock boundary vectors and live-to-trace equality.

## Decision

Selected: one deterministic fixed-step lifecycle core with imperative adapters and frozen canonical protocols.

The only lifecycle API is:

~~~python
initial_state(config: GameConfig) -> GameState
advance(state: GameState,
        commands: tuple[TickCommand, ...],
        config: GameConfig) -> StepResult
snapshot_of(state: GameState, config: GameConfig) -> CanonicalSnapshot
~~~

There is no separate transition_app, new_game, or public PLAYING-only step. simulation.py owns every transition and, for PLAYING, the complete ten-phase pipeline. `snapshot_of` is a pure projection of its input state and must equal the snapshot in the `StepResult` that returned that state.

`initial_state` is total and exact: START, session 0, tick -1, score/counts 0, angle -90, next_fire_tick 0, next_entity_seq 0, false held inputs, empty entities/pending releases, deadlines helicopter 120/bomber 1440, all six denial counters 0, terminal cause null, and `rng_state=0`. That zero is `PRESESSION_RNG_STATE`, a canonical uint64 sentinel disambiguated by START; initialization performs no PCG transition. ENTER replaces it with the PRD two-transition expansion of the session seed (default session 0 produces `10103668100681665643`).

Control slots are addressed as `(target session,-1)`: START targets session 0 and GAME_OVER targets session+1. ENTER resets and emits a phase-0 transition plus snapshot but does not run tick 0 in the same call. The next call runs PLAYING tick 0. A PLAYING call processes current tick t and returns tick t+1, even if phase 9 selects GAME_OVER; terminal events/snapshot remain stamped t. `GameState.difficulty` is committed only in phase 2 as `min(5,t//7200)` and phase-10/snapshot_of copy it; returning tick t+1 never pre-advances it. Tick 7199 returns tick 7200/difficulty 0, tick 7200 returns tick 7201/difficulty 1 after the phase-2 event, terminal at 7199 freezes difficulty 0, later boundaries follow the same before/at rule, and restart resets 0. EXIT is terminal. Phase-0 envelope tick is the command-address tick; CanonicalSnapshot.tick is always the returned state tick.

Only the exact per-state command groups in RFC-001 are accepted. Validation is atomic. Invalid address, ordinal, duplicate/conflicting held transition, ENTER in PLAYING, mixed exit command, or call after EXIT changes no state, emits no gameplay byte, and consumes no RNG. Exit changes only app_state: START exit retains the exact initial session 0/tick -1/sentinel state; PLAYING exit retains the current session/tick and complete live model and uses that tick in both phase-0 envelopes; GAME_OVER exit is commanded at `(s+1,-1)` but does not create session s+1, retains completed session s and next tick t+1 plus every model field/cause, and uses envelope tick -1 with snapshot tick t+1. Esc/CLOSE in PLAYING exits before all gameplay phases.

All public collections are tuples and all public carriers are frozen, slotted value types. Entity is a complete tagged union of Projectile, Helicopter, Parachutist, Bomber, and Bomb. ReleaseStatus is a complete union of NoOpportunity, Armed, Triggered, and Spent. Payload is recursively FrozenScalar, tuple, or key-sorted FrozenObject. Loaders and builders recursively copy-freeze; no public mutable or aliased builder escapes. Immutable unchanged values may be structurally shared.

CanonicalSnapshot is a pure model snapshot with the exact exhaustive serialization in RFC-001. It contains app/session/tick, score/counts/difficulty, cannon/fire, input, RNG, allocator, deadlines, denial counters, pending releases, terminal cause, and sorted complete entity unions. It never contains FPS, clocks, clamp, overlay, writer, display, trace, build, candidate, or manifest values. Those belong to adapter-owned DiagnosticProjection, which has no gameplay encoder. encode_snapshot accepts only CanonicalSnapshot.

Canonical trace, event, snapshot, config, direction, diagnostic-summary, candidate-manifest, fixture-manifest, and licensing protocols are the exact v1 contracts in RFC-001. Serialized `child_release_denied.payload.child_type` is exactly lowercase `parachutist|bomb`; internal ChildKind enums may remain uppercase, and schemas/goldens use lowercase. Trace `session_count` is exactly the ENTER/session-creation count and accepts 0 only for a sole START exit; a GAME_OVER exit-only target slot is never counted. The final explicit exit is either PLAYING `(N-1,t)` or GAME_OVER `(N,-1)`. EOF at natural GAME_OVER is clean early completion without implicit EXIT; EOF in PLAYING supplies empty groups until the 0..72,000,000 maximum PLAYING-call budget, and success at budget adds no transition. Unconsumed or dynamically unreachable commands are exit 2. Trace identity is input identity; CandidateIdentity is separate run provenance and never enters gameplay JSONL. Equal-tick ordinals, duplicate/conflict rejection, EOF, invalid records, multi-session rules, event vocabulary/payloads, snapshot union keys, encoding, nulls, Unicode, LF, and exact error timing are fixed rather than implementation choices.

Production contains exactly 15 modules. input_trace.py, headless.py, and diagnostics.py are standard-library-only. diagnostics.py is legal from cli.py, headless.py, and app.py and owns the exhaustive noncanonical summary plus sanitized error construction; cli.py alone owns status/stderr. Pygame imports occur only in app.py, input_pygame.py, and render.py below interactive dispatch. A Pygame-absent subprocess plus rejecting import hook must execute headless golden replay and summary, import diagnostics, and expose no pygame module.

Live time uses time.monotonic_ns and integer nanoseconds*120. A PLAYING frame accepts at most 250,000,000 ns and records the remainder as clamped. The poll timestamp is sampled immediately before event.get. On every accepted START->PLAYING or GAME_OVER->PLAYING Enter, after the core transition the adapter atomically sets epoch and previous sample to that transition poll timestamp and zeros accepted_elapsed_units, accumulator_units, clamped_ns, and clamp_count. It discards transition-frame delta, all START/GAME_OVER dwell and render debt, clears every pending buffered held edge, and sets projected Left/Right/Fire latches false. The next poll is the first source of new-session elapsed time; a physical held key remains logically up until a later nonrepeat DOWN and orphan UP is filtered. START/GAME_OVER target -1 slots independent of clock; PLAYING uses exact ceil assignment, first Esc/QUIT replacement, projected-latch filtering, and stable ordinals. EXIT/GAME_OVER clears buffers; F3 is diagnostic and SDL timestamps are ignored.

Normative vectors: a five-second START dwell ending at transition poll R rebases epoch=previous=R with accepted=accumulator=clamped=clamp_count=0, empty buffer and false latches, so the next same-time poll maps u=0/tick 0. An in-session 300 ms stall accepts 250 ms, adds 30,000,000,000 units, clamps 50 ms, maps its event to tick 30 and catches up ticks 0..29 empty. A later GAME_OVER restart at R2, despite any dwell or clamped transition delta, again rebases and begins u=0/tick 0. Boundary B-1/B/B+1, late, mixed-poll, multiple-exit, target-session and live-to-trace vectors remain mandatory.

The CLI has exactly the long-option grammar in RFC-001: mutually exclusive interactive/headless (interactive default); headless-only required external regular-file `--trace` and required canonical decimal `--ticks`; optional external `--config`, `--directions`, and `--release-manifest` with exact packaged defaults; optional gameplay and diagnostic destinations; and `--overwrite`. Schemas/fixture/asset/license resources have no external override. Headless gameplay defaults to stdout; interactive gameplay and all diagnostic summaries default to no sink. Only one sink may own stdout, stderr belongs only to cli.py, inputs/outputs and output/output aliases are rejected, overwrite never follows/replaces symlinks or special files, and file outputs use exclusive sibling temps plus flush/fsync/ordered atomic replacement. Gameplay stdout BrokenPipe is exit 4 before one full LF record and clean 0 after one full record; diagnostic BrokenPipe is always 4. Validation precedes state/output/temp creation; first-primary-failure precedence and the exact 0..4 exit table are normative.

The local artifact store is bundled package data resolved through importlib.resources, never cwd. Packaging uses setuptools.build_meta with the exact pinned build requirements in RFC-001, a hash-locked Pygame dependency, editable/wheel resource parity, complete asset/license and release manifests, and absent optional sound.

The Q1.30 table is frozen by RFC-001’s library-independent exact-rational algorithm: the stated 100-decimal PI rational, exactly 80 sine/cosine Taylor terms, unbounded rational arithmetic, and round-half-away to 2^30. Its canonical length is 4561 bytes, SHA-256 `215db132f1ff91312085a5a7c0d8116b43730213e8399a72ad13779d183f95a6`, and exact squared-magnitude tolerance is 1176729507, with the three normative anchor pairs. No library, precision context, runtime trig, coder, or fixture author chooses values.

DiagnosticProjection and its single noncanonical summary exhaustively carry every active-PRD diagnostic field: base/effective seed, session, PRNG/candidate/build/revision/manifest and config/direction/event digests; final tick, integer simulation time, committed difficulty, deadlines, pending releases, score, sides and terminal cause; current/peak per-type/total counts, all denial counters, derived lowercase child-denial totals, culls and error count; interactive raw/accepted/clamped clock, clamp count, rendered frames and current/rolling/average FPS; gameplay digest and explicit ordered-event linkage by emission count, first/last EventLinks with raw-record digests, and stream digest. In headless those eight interactive-only clock/render/FPS fields are exactly null while all other fields remain required. Diagnostics is never accepted by the gameplay encoder and cannot change core state, bytes, order, or status.

Before any coder Green, a non-coder must freeze reviewed PCG, bounded rejection, Q/rounding, Q1.30 direction, config/trace/event/snapshot schemas, valid/invalid traces, every event payload, and full replay bytes with exact SHA-256 digests and derivation provenance. Required control bytes cover START ENTER and both exits, PLAYING ESC/CLOSE at tick 0 and a non-empty later tick, all three natural terminal causes, GAME_OVER ESC/CLOSE and restart, exact header/session-count accepted/rejected neighbors, EOF/budget/unreachable-session behavior, every state-aware live vector, and the complete CLI/resource/path/output/BrokenPipe/exit matrix. Implementation-generated expectations, semantic-only JSON comparisons, wildcards, and placeholders are inadmissible.

cli.py is the single error and process-exit owner. Gameplay output never contains errors. Its at-most-one stderr JSONL record has the RFC-exact `error_code,exception_class,record_index,stage,tick` order; record_index is one-based only for trace rejection and null otherwise, and no input/path/message/stack is exposed. File output uses bounded streaming, exclusive sibling temp, flush/fsync, atomic replace, and validated cleanup. Required sink/disk/fsync/replace failures use exit 4; validation uses 2; candidate mismatch 3; internal/invariant 1; clean termination 0. Broken stdout after at least one complete LF record is clean 0; before that is 4. The stderr attempt cannot change the primary exit. Interactive writer backpressure is bounded to 1024 complete records, pauses rather than drops/reorders, and fails after 2 seconds without progress.

The saturated benchmark and budgets in RFC-001 are architectural acceptance constraints: advance p99 <=4 ms/max <=8 ms on M1-M3; normal two-tick input/simulation <=8 ms, render <=6 ms, diagnostics/enqueue <=2 ms; PRD average remains >=58 FPS; headless memory growth after warm-up <=32 MiB. Performance data remains diagnostic and cannot change canonical gameplay.

## Detailed Lifecycle Table

| State | Command address/group | Core action |
|---|---|---|
| START | (0,-1), ENTER_DOWN | Reset session 0; START->PLAYING; phase-0 snapshot; tick 0 deferred |
| START | (0,-1), ESC_DOWN or CLOSE | Change only app_state; envelopes -1; state/snapshot session 0,tick -1,rng sentinel 0; clean exit |
| PLAYING | current session/tick, held transitions or empty | Run phases 1..10 once; increment next tick |
| PLAYING | current session/tick, sole ESC_DOWN or CLOSE | Change only app_state; envelopes/state/snapshot retain current session/tick; no gameplay phase/increment |
| PLAYING terminal | phase-9 selection | Commit earlier effects; terminal_selected; PLAYING->GAME_OVER; terminal snapshot |
| GAME_OVER | (session+1,-1), ENTER_DOWN | Full reset/new seed; GAME_OVER->PLAYING; tick 0 deferred |
| GAME_OVER | (s+1,-1), ESC_DOWN or CLOSE | Change only app_state; envelope -1/payload session s; state/snapshot retain completed session s,next tick t+1 and full terminal model |
| EXIT | any | LifecycleError; no output/mutation/RNG |

Reset semantics, event ordering, snapshot keys, and command validity are not adapter policy. app.py and headless.py only supply validated commands and consume StepResult.

## Component and Dependency Decision

C4 Level 2 contains one executable and one local artifact store. Module groups are C4 Level 3 components:

- CLI/failure boundary -> config/resources and lazy interactive or headless dispatch.
- Headless -> input_trace, simulation, events, config, model, standard-library diagnostics only.
- Interactive app -> input_pygame, simulation, render, standard-library diagnostics.
- CLI -> standard-library diagnostics for shared summary/error construction; cli remains the only status/stderr owner.
- Simulation -> model, fixed, rng, collision, events, config.
- Artifact store -> config, trace and schema validators.
- Simulation -> immutable events/snapshot -> gameplay writer, renderer, diagnostics.
- Validation, invariant and output errors flow outward to CLI; no inner component writes/terminates.

The 15 exact module names and responsibilities are normative in RFC-001.

## Final Resolution Constraints and Proof Vectors

These constraints are normative and control over any earlier shorthand in this ADR:

- GameState stores committed difficulty; only phase 2 of processed tick t changes it. Required exact snapshot_of/event goldens cover 7199, 7200, every later boundary, terminal at 7199/7200, and restart.
- events-v1 child_release_denied child_type is lowercase only; schemas and all golden bytes/digests follow it.
- diagnostics.py is standard-library-only and sits on legal CLI/headless/app dependency edges. C4 L3 therefore includes headless -> diagnostics and CLI -> diagnostics; Pygame imports remain confined to app/input_pygame/render. The Pygame-absent subprocess emits both gameplay and headless summary with unavailable values null.
- The direction table must reproduce the exact algorithm, anchors, 4561-byte length, digest, and tolerance before Green; an independently invented oracle is inadmissible.
- Clock proof includes nonzero START and GAME_OVER dwell, a clamped transition-frame delta, in-session clamp catch-up, full rebase, and buffered held/latch reset. Transition-frame and pre-session time never enter a new session.
- Diagnostic summary proof covers every enumerated PRD field and exact ordered-event linkage while remaining noncanonical and gameplay-inert.

## Alternatives Considered

| Option | Verdict | Reason |
|---|---|---|
| Total lifecycle core plus split adapters | Chosen | One replayable seam; exact control/reset/output behavior; true SDL-free proof |
| Separate transition_app plus PLAYING step | Rejected | Splits ownership and loses transition events/snapshots/config reset inputs |
| Frame-driven Pygame object | Rejected | Couples gameplay to delivery/render cadence |
| Mixed input.py with lazy Pygame import | Rejected | Import safety becomes convention and makes headless proof ambiguous |
| Diagnostic fields inside a serializable render snapshot | Rejected | Wall time/render cadence can contaminate canonical bytes |
| Separate interactive/headless simulations | Rejected | Duplicates gameplay and invalidates proof |
| Mutable dict/list inside frozen dataclasses | Rejected | Shallow immutability permits alias mutation |
| Runtime-authored schemas/goldens | Rejected | Lets implementation define its own oracle |
| ECS/physics framework | Rejected | Adds uncontrolled iteration/numeric behavior without MVP need |

## Consequences

### Positive

- Lifecycle, restart, terminal freeze, and tick semantics have one owner and one return type.
- Headless proves the shipped core without importing Pygame.
- Gameplay snapshots are pure, exact, deeply immutable, and diagnostic-independent.
- Trace/event/config/snapshot bytes and rejection behavior are reproducible.
- Clock behavior is implementable with integer arithmetic and boundary fixtures.
- Packaging/resource and output failures have stable cross-mode behavior.
- Independent pre-Green fixtures prevent shared implementation/oracle defects.

### Negative

- Fifteen modules, more value types, schema files, fixtures, manifests, and validation code.
- Lifecycle control tick -1 is a protocol concept that adapters and reviewers must understand.
- Canonical protocol changes require versioning and invalidate candidate evidence.
- Pure publication allocates values; private builders and immutable structural sharing require discipline.
- Synchronous correctness and bounded backpressure can pause rendering or fail a run on slow output.

### Risks and mitigations

- Adapter imports core internals: static dependency/call tests.
- Mutable alias escapes: nested adversarial mutation tests retaining old states/results.
- Floats/RNG leak: numeric lint/review and independent golden call traces.
- OS event variance: exact clock/poll rules, normalized trace capture, manifested empirical tests.
- Resource drift: importlib.resources and editable/clean-wheel byte comparison.
- Disk/output ambiguity: one owner, exact exit table, atomic writer fault injection.
- Performance regression: saturated benchmark, per-stage budgets, diagnostic-only counters.

## Invariants

- advance is the sole lifecycle and tick transition API.
- PLAYING executes all ten phases once and only once, in PRD order.
- Only immutable TickCommand tuples enter; only immutable StepResult values leave.
- Core imports no Pygame, clock, filesystem, locale, environment, network, renderer, diagnostics, or process state during advance.
- Pygame is absent from every headless transitive import, including diagnostics and summary encoding.
- Gameplay uses only integer Q/tick/count/enum/digest values and the explicit PCG state.
- Denials, rendering, diagnostics, errors, and lifecycle controls consume no gameplay RNG.
- Global cap precedes subtype cap; child attempts are one-shot; aircraft denials retry exactly 60 ticks.
- Entity and event order is deterministic; no unordered container iteration is a tie-breaker.
- CanonicalSnapshot contains no adapter/diagnostic/candidate data, excludes removed entities, and copies committed difficulty rather than deriving it from next tick.
- CandidateIdentity is separate provenance; trace and gameplay bytes do not embed it.
- PRESESSION_RNG_STATE is exactly 0 and only START-origin state carries its sentinel meaning; no seed expansion occurs before ENTER.
- Exit never clears/reseeds/increments: origin-specific envelope, returned-state, CanonicalSnapshot, and snapshot_of ticks/sessions are exact.
- Trace session_count counts ENTER-created sessions only; natural GAME_OVER EOF is clean, the PLAYING budget is a maximum, and no implicit EXIT is synthesized.
- Pygame control addressing is state-aware; accepted Enter fully rebases clock/buffer/latches, and lifecycle/mixed-poll/exit/held ordering is normative.
- The public CLI grammar, resource defaults/overrides, sink ownership, collisions, overwrite, atomic order, BrokenPipe, and exit precedence are closed decisions.
- No Green implementation starts without independent exact constants and digests.

## Evidence Requirements

Before Green:

- Independent fixture manifest with exact PCG/Q/direction/schema/trace/event/snapshot/replay bytes, all lifecycle exit/control origins, trace header/session/EOF/budget cases, live normalization, CLI/path/output/BrokenPipe cases, digests, derivation method, identity, and timestamp.
- Structural validation and dependency specification tests prepared Red.

After Build:

- Complete lifecycle/multi-session vectors, exact START sentinel and every exit projection/snapshot_of result, headless natural-terminal/budget behavior, and invalid-command atomicity.
- Nested alias/immutability and diagnostic-mutation byte parity.
- Pygame-uninstalled import/run subprocess and sys.modules proof.
- Clock boundary/clamp/tie/late/catch-up vectors; state-aware lifecycle target-session, mixed-poll, multiple-exit, held-filter and ordinal vectors; live normalized trace equals headless bytes.
- Editable versus clean-wheel resource/digest/output equality.
- Every event vocabulary/payload/schema and rejection/golden byte fixture.
- Exhaustive CLI grammar/default/resource/path matrix; disk full, slow sink, both BrokenPipe branches, stdout/stderr ownership, overwrite/no-clobber races, temp/fsync/ordered replace cleanup tests and exit precedence.
- Saturated benchmark, memory, 10-minute M1-M3 FPS, replay and all PRD evidence.
- Independent Standard reviewer/Guardian before activation and independent Prove after Build.

## Preconditions

- [ ] RFC-001 is valid and later activated only through guarded Standard lifecycle.
- [ ] Active independent Evidence and fresh Guardian PASS exist for that exact RFC revision.
- [ ] Exact pre-Green fixture constants/digests exist with non-coder provenance.
- [ ] Canonical resource, package, lock, manifest and license contracts are frozen.
- [ ] Build readiness/unlock succeeds; draft status alone never authorizes source/test writes.

## Postconditions / Definition of Done

- [ ] Exactly 15 production modules obey the dependency graph.
- [ ] Headless imports/runs with Pygame absent and matches interactive normalized trace.
- [ ] Lifecycle, immutable snapshot, protocols, clock, packaging, outputs, exits, cleanup and budgets pass exact tests.
- [ ] M1-M3 candidate-bound replay/performance and PRD independent Prove obligations pass.
- [ ] Implementer and verifier remain distinct.

## Admissibility

- NOT a separate transition_app/new_game/public PLAYING-only step.
- NOT START->PLAYING and tick 0 in one call.
- NOT seeding PCG in initial_state, clearing/reseeding on exit, counting a GAME_OVER exit target as a session, or synthesizing headless EXIT at EOF/budget.
- NOT Pygame/SDL import in headless transitive dependencies.
- NOT dict/list/set/MappingProxyType or mutable alias in public state/result/payload.
- NOT DiagnosticProjection passed to gameplay encoder or candidate identity embedded in gameplay bytes.
- NOT incomplete/unknown event payloads or permissive trace/config schemas.
- NOT float, runtime trig, SDL timestamp, locale parsing, platform newline/key order.
- NOT runtime/coder-generated expected goldens.
- NOT dropped/reordered output on backpressure or multiple components emitting errors.
- NOT clock-addressed START/GAME_OVER controls, mixed lifecycle/held TickCommands, implicit CLI modes/resources/sinks, stdin traces, output/input aliases, symlink overwrite, or ambiguous BrokenPipe status.
- NOT cwd-relative packaged resources or unlocked dependency ranges.

## Validity and Refresh Triggers

Revisit before multiplayer/network synchronization, variable timestep mechanics, authoritative persistence, non-Python engine, entity scale beyond the bounded MVP, schema v2, changed lifecycle control addressing, or feedback interpolation. A renderer/font/Pygame patch does not change the decision if boundaries remain, but it changes candidate identity and requires affected evidence. Any proposal to merge trace/Pygame input, add diagnostics to CanonicalSnapshot, loosen deep immutability, or split lifecycle ownership requires RFC/ADR review.

## Rollback Plan

On replay divergence, lifecycle ambiguity, headless Pygame import, alias mutation, protocol mismatch, output corruption, or budget failure, withdraw the candidate tuple; restore the last passing code/config/direction/schema/fixture/lock/manifest set; verify raw resource digests; rerun frozen golden and manifested checks; and create a governed RFC/ADR revision before changing the architecture. There is no external service or user-data migration. Blast radius is 15 production modules, canonical resources, packaging/lock metadata, and mirrored tests.

## Weakest Link

The weakest empirical link remains real OS/Pygame event delivery before polling. The decision minimizes but cannot eliminate it: poll time rather than SDL timestamp is authoritative, integer assignment is exact, normalized traces preserve observed commands, and portability claims remain bound to exact M1-M3 manifests. No empirical reliability score is claimed here.

## AI Guidance

Preserve the single advance seam, exact pre-session/exit projections, phase owner, immutable union types, diagnostic separation, header/session-count and headless completion rules, state-aware live normalization, exhaustive CLI/resource/sink contract, integer clock, stdlib-only headless path, pre-Green independent oracle, single error owner, and output/performance contracts. Treat any deviation as an RFC/ADR conflict, not a local refactor.

## Implementation Plan

### Phase 0 — Contract/oracle Red

Freeze independent constants, schemas, all lifecycle/control/headless/live/CLI golden bytes and rejections/digests, dependency tests, packaging/resources/manifests, and output fault cases.

### Phase 1 — Immutable lifecycle core

Implement model/fixed/rng/config and exact initial_state/advance lifecycle/reset/exit projection/events/snapshot.

### Phase 2 — PLAYING core

Implement collisions and all ten phases under frozen fixtures.

### Phase 3 — Headless and canonical output

Implement stdlib trace parser, header/session-count and EOF/budget state machine, headless replay, atomic writer, Pygame-absent and wheel parity.

### Phase 4 — Pygame and diagnostics

Implement state-aware exact clock/input normalization, exhaustive CLI/output ownership, rendering, separate DiagnosticProjection, backpressure.

### Phase 5 — Independent proof

Run full lifecycle, protocol, M1-M3, performance, accessibility, provenance, 100-seed and learnability evidence.

## Affected Files

Exactly 15 production Python modules as listed in RFC-001, plus canonical config/direction/schema/control-exit-live-CLI fixture/manifest/license resources, pyproject/requirements lock, documentation, and mirrored tests. No module is added: model/simulation own state and exit projection; input_trace/headless own header/session/EOF/budget execution; input_pygame/app own state-aware polling; cli/events/diagnostics own grammar, sinks, atomicity, diagnostics, and exit status. C4 L2 is one executable plus local artifact store; C4 L3 maps all components and validation/error/output flows.

## Unresolved Assumptions

Real event delivery fidelity, exact M1-M3 performance, system-font fallback, accessibility, learnability, silhouette identification, candidate balance, and original-expression review remain empirical. There are no unresolved implementation-choice semantics for committed difficulty, lowercase child serialization, headless diagnostics, ordered-event linkage, session clock rebase/buffer state, or direction derivation/tolerance. Optional sound remains absent with an exact empty manifest list.
