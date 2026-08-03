---
depth: standard
id: RFC-003
kind: rfc
links:
- target: RFC-002
  relation: based_on
- target: PRD-001
  relation: based_on
status: active
title: 'SPARC architecture: deterministic Operation Skyshield MVP (public help repair)'
---

# RFC-003: SPARC Architecture — Deterministic Operation Skyshield MVP (Public Help Repair)

## Reopen Control

- Reopened from deprecated RFC-002 after independent Phase-0 oracle EVID-041 found that one exact public `--help` sentence contradicted active PRD-001's product-naming boundary.
- This draft preserves the complete RFC-002 deterministic architecture and changes exactly one semantic contract: the public help description is original-project wording, with its exact byte length and digest republished below.
- Parent product contract remains active PRD-001. This draft is not Build authorization and does not activate itself or any Evidence.
- `SCHEMAFREEZE_VERSION=schemafreeze-v1`; normative generator runtime remains CPython 3.12.10 with no third-party modules. Appendix A is unchanged and authoritative at 9969 UTF-8/LF bytes with SHA-256 `cb8c53dfb5918970c7a9a263dfc918cb1c7956f87f0a8b543431903a331a5cf3`.

## Phase-0 Byte-Authority Repair

### Schema documents

Appendix A deterministically constructs the complete JSON values for `schemas/config-v1.json`, `schemas/trace-v1.json`, `schemas/events-v1.json`, `schemas/snapshot-v1.json`, and `schemas/fixture-manifest-v1.json`. For each document, authoritative bytes are exactly `json.dumps(value,ensure_ascii=False,separators=(",",":"),sort_keys=True).encode("utf-8") + b"\n"` under CPython 3.12.10. UTF-8 BOM, CRLF, alternate `$id`, title, descriptions, `$defs` layout, key order, whitespace, or an equivalent schema with different bytes is a CandidateError. Runtime stream/order/cross-record constraints remain the stricter RFC clauses and are checked in addition to per-record JSON Schema.

| resource | bytes | lowercase SHA-256 |
|---|---:|---|
| schemas/config-v1.json | 6951 | `22e96a738b89c87bf47c1c108a13c7900f48eacfdb1562a5468c6f1696e43c80` |
| schemas/events-v1.json | 24951 | `7343916ba3519313793151eaec6a0cdedb06750d0abe16c4480d8ad20b579169` |
| schemas/fixture-manifest-v1.json | 907 | `d30fda3f1aa2630784d175c63b312455c6fa5dbe70f8bdbbf9060e7266a651d3` |
| schemas/snapshot-v1.json | 8715 | `aacbef7b7c1ddd9c6b1dbe19e1de6dff456f75b93d30eaa55dc33e7d80577049` |
| schemas/trace-v1.json | 992 | `7e644bfd6984a43d45fbee4c78d47b64e3fcc2f2de517c62a8154171b372e2ac` |

### Exact fixture-manifest encoding

`manifests/fixtures-v1.json` is a single canonical JSON object with exact top-level keys `fixtures,schema_version`; `schema_version` is integer 1. `fixtures` is non-empty and every row has exactly the lexicographic keys `derivation_method,independent_reviewer,path,reviewed_at,sha256` with the domains frozen by `fixture-manifest-v1.json`. Rows are strictly increasing by raw Unicode-code-point `path`, with no duplicate path or digest. `path` is package-relative and begins `fixtures/`; no `..`, empty segment, backslash, absolute path, or percent encoding is allowed. `reviewed_at` is UTC whole seconds exactly `YYYY-MM-DDTHH:MM:SSZ`. The manifest is encoded by the same canonical encoder and exactly one LF. Each row digest covers the exact referenced raw bytes, never normalized bytes. Manifest digest is computed over the complete manifest raw bytes and is stored only in release/candidate metadata, never recursively inside this manifest.

`derivation_method` is closed to `exact-rational`, `hand-derived-state`, `normative-rfc-bytes`, `schemafreeze-v1`, `trace-construction`, and `fault-injection`. Each schema row uses `schemafreeze-v1`; exact RFC snippets use `normative-rfc-bytes`; arithmetic vectors use `exact-rational`; constructed lifecycle snapshots use `hand-derived-state`; trace families use `trace-construction`; injected sink/OS failures use `fault-injection`. The independent oracle chooses fixture timestamps and reviewer identity before Green, but once recorded those manifest bytes and their digest are immutable evidence-bound inputs; the candidate cannot generate or rewrite them.

### Closed sanitized error protocol

The stderr record remains exactly one UTF-8/LF JSON object with fixed key order `error_code,exception_class,record_index,stage,tick`. The three string fields use only the following closed enums:

- `exception_class`: `CLI_ERROR`, `CONFIG_ERROR`, `TRACE_ERROR`, `LIFECYCLE_ERROR`, `SCHEMA_ERROR`, `CANDIDATE_ERROR`, `OUTPUT_ERROR`, `INVARIANT_ERROR`, `INTERNAL_ERROR`.
- `stage`: `CLI_PARSE`, `PATH_VALIDATE`, `RESOURCE_VALIDATE`, `TRACE_VALIDATE`, `INITIALIZE`, `SIMULATE`, `GAMEPLAY_WRITE`, `DIAGNOSTIC_WRITE`, `FINALIZE`.
- `error_code`: `CLI_UNKNOWN_OPTION`, `CLI_POSITIONAL_TOKEN`, `CLI_MISSING_VALUE`, `CLI_DUPLICATE_OPTION`, `CLI_MODE_CONFLICT`, `CLI_HELP_NOT_STANDALONE`, `CLI_VERSION_NOT_STANDALONE`, `CLI_HEADLESS_REQUIRES_TRACE`, `CLI_HEADLESS_REQUIRES_TICKS`, `CLI_INTERACTIVE_FORBIDS_TRACE`, `CLI_INTERACTIVE_FORBIDS_TICKS`, `CLI_TICKS_INVALID`, `CLI_PATH_INVALID`, `CLI_OUTPUT_STDOUT_CONFLICT`, `CLI_OVERWRITE_WITHOUT_FILE`, `PATH_INPUT_NOT_REGULAR`, `PATH_OUTPUT_PARENT_INVALID`, `PATH_OUTPUT_TYPE_INVALID`, `PATH_COLLISION`, `PATH_TARGET_EXISTS`, `RESOURCE_TOO_LARGE`, `RESOURCE_UTF8_INVALID`, `RESOURCE_NONCANONICAL`, `SCHEMA_VALIDATION_FAILED`, `RESOURCE_DIGEST_MISMATCH`, `MANIFEST_INVALID`, `CANDIDATE_IDENTITY_MISMATCH`, `TRACE_BOM`, `TRACE_CRLF`, `TRACE_BLANK_LINE`, `TRACE_UTF8_INVALID`, `TRACE_JSON_INVALID`, `TRACE_DUPLICATE_KEY`, `TRACE_NONCANONICAL_JSON`, `TRACE_HEADER_MISSING`, `TRACE_HEADER_DUPLICATE`, `TRACE_RECORD_SHAPE`, `TRACE_UNKNOWN_KIND`, `TRACE_ORDER`, `TRACE_DUPLICATE_RECORD`, `TRACE_ORDINAL_GAP`, `TRACE_SESSION_GAP`, `TRACE_SESSION_COUNT_MISMATCH`, `TRACE_HELD_REPEAT_DOWN`, `TRACE_HELD_ORPHAN_UP`, `TRACE_HELD_CONFLICT`, `TRACE_LIFECYCLE_MIX`, `TRACE_COMMAND_AFTER_EXIT`, `TRACE_TICK_BUDGET`, `TRACE_SIZE_LIMIT`, `LIFECYCLE_UNREACHABLE_COMMAND`, `LIFECYCLE_ADVANCE_AFTER_EXIT`, `COMMAND_ADDRESS_INVALID`, `COMMAND_GROUP_INVALID`, `OUTPUT_OPEN_FAILED`, `OUTPUT_WRITE_FAILED`, `OUTPUT_FLUSH_FAILED`, `OUTPUT_FSYNC_FAILED`, `OUTPUT_REPLACE_FAILED`, `OUTPUT_BROKEN_PIPE_EMPTY`, `OUTPUT_BACKPRESSURE_TIMEOUT`, `INVARIANT_BROKEN`, `INTERNAL_UNEXPECTED`.

Mapping is exhaustive and first-match in execution order: CLI grammar codes -> `CLI_ERROR/CLI_PARSE`; path codes -> `CLI_ERROR/PATH_VALIDATE`; `RESOURCE_TOO_LARGE`, `RESOURCE_UTF8_INVALID`, and `RESOURCE_NONCANONICAL` -> `CONFIG_ERROR/RESOURCE_VALIDATE`; `SCHEMA_VALIDATION_FAILED` -> `SCHEMA_ERROR/RESOURCE_VALIDATE`; digest/manifest/candidate codes -> `CANDIDATE_ERROR/RESOURCE_VALIDATE`; every `TRACE_*` code -> `TRACE_ERROR/TRACE_VALIDATE`; `LIFECYCLE_*` -> `LIFECYCLE_ERROR/SIMULATE`; `COMMAND_*` -> `LIFECYCLE_ERROR/INITIALIZE` before first state or `/SIMULATE` afterward; `OUTPUT_*` uses `OUTPUT_ERROR` and the actual `GAMEPLAY_WRITE`, `DIAGNOSTIC_WRITE`, or `FINALIZE` stage; `INVARIANT_BROKEN` -> `INVARIANT_ERROR/SIMULATE`; `INTERNAL_UNEXPECTED` -> `INTERNAL_ERROR` at the stage that caught it. No other pairing is legal.

`record_index` is one-based physical JSONL line number, including the header. It is non-null only for `TRACE_ERROR` and `LIFECYCLE_UNREACHABLE_COMMAND`. The raw-size gate runs before BOM, UTF-8, CRLF, blank-line, JSON, canonical-form, schema, and stream-semantic validation. If the configured maximum is `L` bytes and an `(L+1)`th byte exists, `TRACE_SIZE_LIMIT` wins and its index is `1 +` the number of LF bytes among the first `L` bytes; therefore a crossing in the middle of a line names that current physical line, a crossing on its LF names that line, and a crossing on the first byte after an accepted LF names the next line. The over-limit byte is not decoded or interpreted. `TRACE_BLANK_LINE` names the blank physical line itself. `TRACE_HEADER_MISSING` uses 1 for both empty input and any non-empty input whose first physical line is not a header. Encoding/BOM/CRLF/JSON/duplicate-key/noncanonical/shape/kind errors use the offending physical line; duplicate header/order/duplicate/ordinal/session/held/lifecycle-mix/after-exit use the first offending line; session-count mismatch uses header line 1; EOF-only incompleteness uses last physical line plus 1; budget/unreachable data uses the first unconsumed command line. All other records use null. `tick` is null through TRACE_VALIDATE and before `initial_state`; after initialization it is the current authoritative `GameState.tick` at first failure. Error construction never echoes input or paths.

Mandated rejection mapping: CRLF -> `TRACE_CRLF`; duplicate key -> `TRACE_DUPLICATE_KEY`; ordinal 1 without 0 -> `TRACE_ORDINAL_GAP`; out-of-order -> `TRACE_ORDER`; FIRE_UP before DOWN -> `TRACE_HELD_ORPHAN_UP`; ENTER in PLAYING or mixed exit/held -> `TRACE_LIFECYCLE_MIX`; ESC+CLOSE -> `TRACE_LIFECYCLE_MIX`; session gap -> `TRACE_SESSION_GAP`; declared/actual ENTER mismatch -> `TRACE_SESSION_COUNT_MISMATCH`; command after explicit EXIT -> `TRACE_COMMAND_AFTER_EXIT`; beyond ticks -> `TRACE_TICK_BUDGET`; dynamically unreachable future command -> `LIFECYCLE_UNREACHABLE_COMMAND`; unknown `x` -> `TRACE_RECORD_SHAPE`; nonliteral Unicode escape -> `TRACE_NONCANONICAL_JSON`.

### Exact CLI help bytes

`--help` writes exactly the following 1084 UTF-8 bytes, including the blank lines and final LF, and nothing to stderr. SHA-256 is `1b3b5b608733b8abe8f543503991a941e6daceba4d532b46c17892975b7a50a4`:

```text
usage: operation-skyshield [--interactive | --headless] [--config PATH] [--directions PATH] [--release-manifest PATH] [--gameplay-output DEST] [--diagnostic-summary DEST] [--overwrite] [--trace PATH --ticks T]

A deterministic fixed-step artillery defense game.

options:
  --interactive            run the 800x600 Pygame window (default)
  --headless               replay a canonical trace without Pygame
  --config PATH            canonical config-v1 JSON file
  --directions PATH        canonical directions-q30 JSON file
  --release-manifest PATH  canonical release-v1 manifest file
  --gameplay-output DEST   gameplay JSONL destination; '-' is stdout
  --diagnostic-summary DEST
                           diagnostic-summary JSONL destination; '-' is stdout
  --overwrite              replace existing regular-file destinations
  --trace PATH             canonical trace-v1 JSONL file (headless only)
  --ticks T                maximum PLAYING calls, 0..72000000 (headless only)
  --help                   show this help and exit
  --version                show version and exit
```

The implementation may not delegate user-visible formatting to argparse. It may parse with an internal table, but the `--help` branch returns the frozen constant above before normal parser diagnostics. `--version` remains exactly `operation-skyshield 1.0.0\n`.

## Preserved RFC-001 Architecture

The following inherited body is normative except where the preceding repair clauses explicitly supersede byte-authority language.



## Document Control

- Status: draft; depth: Standard.
- Parent: active PRD-001 at canonical updated_at 2026-08-01T22:32:40.828745+00:00.
- Method: SPARC (Specification, Pseudocode, Architecture, Refinement, Completion).
- Scope: architecture and implementation plan only. This draft does not authorize Build, activation, phase movement, source changes, or test changes.
- Related decision: ADR-001 records the same fixed-step, lifecycle, protocol, clock, and dependency decisions.
- Review inputs resolved: EVID-018, EVID-019, EVID-020, EVID-022, EVID-023, EVID-024, and EVID-025.

## Summary

Operation Skyshield is one local Python executable plus a read-only canonical artifact store. A pure 120 Hz integer core owns the complete START, PLAYING, GAME_OVER, and EXIT lifecycle and the ten PLAYING phases. Both the Pygame adapter and the standard-library-only headless adapter call the same authoritative function. Canonical model snapshots are deeply immutable and byte-serializable; timing, FPS, overlay, writer, and platform data exist only in a separate adapter-owned DiagnosticProjection and can never enter gameplay bytes.

Production has exactly 15 Python modules. input_trace.py is standard-library-only and input_pygame.py isolates Pygame. diagnostics.py is also standard-library-only and legal from cli.py, headless.py, and app.py; interactive-only measurements are nullable adapter inputs. Canonical config, direction, trace, event, snapshot, diagnostic-summary, fixture, manifest, and licensing contracts are frozen before coder Green.

## Motivation

PRD-001 fixes gameplay arithmetic, PCG consumption, phase order, collision priority, child-release and cap behavior, lifecycle, logging, accessibility, and proof. EVID-018 and EVID-019 found that the prior draft still let a coder choose lifecycle behavior, canonical protocol semantics, deep immutability, clock mapping, packaging, and the SDL boundary. Those choices affect the acceptance oracle. This revision makes each one executable and reviewable before implementation.

## Goals

- Preserve every active PRD-001 gameplay rule and candidate default.
- Define one lifecycle/tick API with exact state, reset, command, event, snapshot, and exit semantics.
- Make headless import and execution succeed when Pygame is absent.
- Freeze canonical config, trace, event, snapshot, candidate-manifest, and fixture contracts.
- Establish deep immutable publication with no caller/builder aliasing.
- Define an exact integer clock mapping and fake-clock boundary vectors.
- Require independently derived golden constants and digests before coder Green.
- Fix packaging, resource lookup, licensing, performance, output, cleanup, and error ownership.

## Non-Goals

- No implementation, tests, empirical pass claim, activation, scoring, link mutation, phase change, or build unlock.
- No network, persistence, installer, executable bundling, audio requirement, ECS, physics engine, runtime trigonometry, or general-purpose engine.
- No change to PRD-001 balance, geometry, phase order, PCG, acceptance thresholds, or supported manifest families.

## Architecture Hypotheses

### H1 — Total lifecycle purity

If one function advances every app state from immutable state, immutable commands, and immutable config, interactive and headless lifecycle streams will be byte-identical. Falsify with START, tick 0, exit, terminal, restart, and multi-session vectors.

### H2 — Single PLAYING orchestrator

If simulation.py alone owns the ten phases, same-tick visibility, immediate removal, RNG order, cap precedence, and terminal priority remain testable. Falsify with phase fixtures, mutation tests, and import/call-graph checks.

### H3 — Diagnostic separation

If CanonicalSnapshot contains only model-derived values and DiagnosticProjection is adapter-only and has no canonical encoder, clock/render/overlay changes cannot alter gameplay bytes. Falsify by mutating every diagnostic field across identical runs.

### H4 — Dependency-safe command sources

If input_trace.py and headless.py are standard-library-only while Pygame is isolated in input_pygame.py, deterministic proof works with Pygame absent. Falsify in a clean subprocess that blocks importing pygame.

### H5 — Pre-implementation oracle independence

If reviewed constants, schemas, fixture bytes, and their SHA-256 digests exist before coder Green and are derived by a non-coder, implementation cannot define its own oracle. Falsify by provenance and revision-time checks.

### H6 — Integer clock-domain mapping

If live input uses one monotonic_ns epoch, integer clock units, explicit clamp mapping, and stable poll order, boundary assignment is portable and replayable. Falsify with fake-clock vectors and trace round-trip equality.

## SPARC — Specification

### Runtime, numeric, and artifact contracts

- Manifested acceptance runtime is CPython 3.12.10 and Pygame 2.6.1. The window is 800x600, fixed, non-resizable.
- A PLAYING tick is exactly 1/120 second. All gameplay values are Python integers: Q16 positions/velocities/accelerations, Q1.30 direction components, ticks, counts, sequence IDs, enums, and unsigned PCG state.
- Canonical text files are UTF-8 without BOM, use LF only, end in exactly one LF, reject duplicate JSON keys, reject non-shortest JSON integers such as 01 or -0, reject NaN/Infinity/floats, and have no insignificant whitespace. Object keys are lexicographically sorted by Unicode code point except the gameplay envelope, whose fixed key order is specified below. Strings use JSON escaping only for quotation mark, reverse solidus, and U+0000..U+001F; non-ASCII is emitted as UTF-8, never ASCII-escaped.
- SHA-256 is lowercase 64-character hexadecimal over exact raw bytes. A mismatch is CandidateError before initialization.

### Authoritative immutable types

All public carriers are frozen, slotted dataclasses or enums. Public collections are tuples. There is no public dict, list, set, bytearray, iterator backed by a mutable builder, MappingProxyType, or mutable payload.

~~~text
AppState = START | PLAYING | GAME_OVER | EXIT
TerminalCause = BOMB | LEFT_OVERRUN | RIGHT_OVERRUN
CommandKind = LEFT_DOWN | LEFT_UP | RIGHT_DOWN | RIGHT_UP |
              FIRE_DOWN | FIRE_UP | ENTER_DOWN | ESC_DOWN | CLOSE
BodyState = FREE_FALL | CANOPY_DESCENT | UNCONTROLLED_FALL
Direction = LEFT_TO_RIGHT | RIGHT_TO_LEFT
ChildKind = PARACHUTIST | BOMB
ReleaseStatus =
  NoOpportunity
  | Armed(trigger_x_q:int)
  | Triggered(child_kind, trigger_x_q, trigger_y_q, attempt_tick)
  | Spent(child_kind, outcome:ADMITTED|GLOBAL_CAP|SUBTYPE_CAP)

VecQ(x_q:int,y_q:int)
InputState(left:bool,right:bool,fire:bool)
TickCommand(session_index:int,tick:int,ordinal:int,kind:CommandKind)
PendingRelease(parent_seq:int,child_kind:ChildKind,
               trigger_x_q:int,trigger_y_q:int,attempt_tick:int)
SpawnDeadlines(helicopter_tick:int,bomber_tick:int)
DenialCounters(global_cap_denied:int,
               projectile_subtype_denied:int,helicopter_subtype_denied:int,
               parachutist_subtype_denied:int,bomber_subtype_denied:int,
               bomb_subtype_denied:int)

Projectile(seq,pos,vel,age_ticks)
Helicopter(seq,pos,vel,age_ticks,direction,lane_y_q,release_status)
Parachutist(seq,pos,vel,age_ticks,body_state)
Bomber(seq,pos,vel,age_ticks,direction,release_status)
Bomb(seq,pos,vel,age_ticks)
Entity = Projectile | Helicopter | Parachutist | Bomber | Bomb

GameState(app_state,session_index,tick,difficulty,score,left_count,right_count,
          cannon_angle_deg,next_fire_tick,next_entity_seq,rng_state,
          input_state,entities:tuple[Entity,...],
          pending_releases:tuple[PendingRelease,...],
          spawn_deadlines:SpawnDeadlines,denial_counters:DenialCounters,
          terminal_cause:TerminalCause|null)

FrozenScalar = null | bool | int | str
FrozenValue = FrozenScalar | tuple[FrozenValue,...] |
              FrozenObject(items:tuple[tuple[str,FrozenValue],...])
GameEvent(v,tick,phase,ordinal,type,entity_seq,target_seq,payload:FrozenObject)

CanonicalSnapshot(app_state,session_index,tick,score,left_count,right_count,
                  difficulty,cannon_angle_deg,next_fire_tick,next_entity_seq,
                  rng_state,input_state,entities,pending_releases,
                  spawn_deadlines,denial_counters,terminal_cause)
StepResult(state:GameState,events:tuple[GameEvent,...],
           snapshot:CanonicalSnapshot)
EventLink(session_index,tick,phase,ordinal,type,entity_seq,target_seq,raw_record_sha256)
DiagnosticProjection(mode,base_seed,session_index,effective_session_seed,prng_id,
                     config_digest,direction_digest,event_schema_digest,
                     build_digest,build_revision,acceptance_manifest_id,
                     current_tick,simulation_time_units,difficulty,spawn_deadlines,
                     pending_release_count,score,left_count,right_count,last_terminal_cause,
                     current_counts,peak_counts,denial_counters,
                     child_release_denied_totals,culls,error_count,
                     raw_elapsed_ns,accepted_elapsed_units,clamped_ns,clamp_count,
                     rendered_frames,fps_milli,rolling_fps_milli,average_fps_milli,
                     ordered_event_count,first_event_link,last_event_link,
                     gameplay_stream_digest,candidate_identity)
~~~

Entity tuples are strictly increasing by seq; pending releases by (attempt_tick,parent_seq,child_kind); FrozenObject keys strictly increase and are unique. Constructors reject bool where int is expected and enforce integer ranges. Loader, trace parser, and event builder recursively copy and freeze input. A phase-local mutable builder is created only from scalar/immutable values, is never stored in a result, and is discarded after constructing fresh tuples. An unchanged immutable entity may be structurally shared; no mutable object may be shared across input, old state, builder, new state, event, or snapshot. Retaining any prior state/result while advancing later calls cannot change equality, hash, or encoding of the retained value.

### One authoritative lifecycle and tick interface

The only state-transition API is:

~~~python
initial_state(config: GameConfig) -> GameState
advance(state: GameState,
        commands: tuple[TickCommand, ...],
        config: GameConfig) -> StepResult
snapshot_of(state: GameState, config: GameConfig) -> CanonicalSnapshot
~~~

There is no public transition_app, new_game, or PLAYING-only step. app.py and headless.py call advance. `snapshot_of` is a pure field projection: it never changes `app_state`, session, tick, RNG, or any other state field, and its result is identical to the `StepResult.snapshot` produced from that same returned state.

`initial_state(config)` returns this exact value; `PRESESSION_RNG_STATE=0` is a canonical uint64 sentinel, not an expanded seed and not a gameplay sample. Its meaning is disambiguated by `app_state=START`; no separate initialized flag exists:

~~~text
GameState(app_state=START,session_index=0,tick=-1,difficulty=0,score=0,
          left_count=0,right_count=0,cannon_angle_deg=-90,
          next_fire_tick=0,next_entity_seq=0,rng_state=0,
          input_state=InputState(False,False,False),entities=(),
          pending_releases=(),spawn_deadlines=SpawnDeadlines(120,1440),
          denial_counters=DenialCounters(0,0,0,0,0,0),terminal_cause=null)
~~~

No PCG transition occurs in `initial_state`. Accepting ENTER replaces the sentinel with the exact two-transition expansion of `(base_seed+session_index) mod 2^64`; for the default session-0 seed 1981 the first PLAYING state has `rng_state=10103668100681665643`. Accepting START exit preserves every initial field except `app_state=EXIT`.

Addressing:

- A non-playing control slot is (target session_index, tick=-1). Initial START targets session 0. GAME_OVER restart/exit targets current session_index+1.
- A PLAYING call is (current session_index, current nonnegative tick).
- EXIT is terminal. advance on EXIT is invalid and raises LifecycleError.
- Each accepted control slot or PLAYING tick emits exactly one final CanonicalSnapshot. Phase-0 lifecycle envelopes use the command address tick: START and GAME_OVER control slots use -1; PLAYING exit uses its current nonnegative tick. PLAYING phase-10 snapshots use the processed tick. `CanonicalSnapshot.tick` is always copied from the returned `GameState.tick`; it need not equal the lifecycle envelope tick after GAME_OVER exit.
- State.tick is the next PLAYING tick while PLAYING. After processing tick t, the returned state.tick is t+1 even when phase 9 changes app_state to GAME_OVER; the terminal event and snapshot envelope still use t. A GAME_OVER state therefore retains next tick t+1 but its next command address is (session+1,-1).

Per-state call table:

| State | Allowed command group | Result |
|---|---|---|
| START | exactly ENTER_DOWN at (0,-1) | reset session 0, emit state_transition START->PLAYING, snapshot at (0,-1); no PLAYING phase runs |
| START | exactly ESC_DOWN or CLOSE at (0,-1) | return the exact initial value with only app_state=EXIT; transition/snapshot envelopes tick=-1; returned state and snapshot session=0,tick=-1; clean exit |
| PLAYING | zero or more held-key transitions at current address | execute phases 1..10 once; increment tick |
| PLAYING | exactly one ESC_DOWN or CLOSE, with no other command | let current address be (s,t); preserve every field except app_state=EXIT; both envelopes use session s,tick=t,phase=0; returned state and CanonicalSnapshot use session s,tick=t; execute no PLAYING phase and do not increment tick |
| PLAYING | terminal chosen in phase 9 | commit all earlier effects, emit terminal_selected then PLAYING->GAME_OVER, freeze, emit terminal snapshot |
| GAME_OVER | exactly ENTER_DOWN at (session+1,-1) | reset new session index, emit GAME_OVER->PLAYING and snapshot; next call is new session tick 0 |
| GAME_OVER | exactly ESC_DOWN or CLOSE at (s+1,-1) | address the unused next-session slot but do not create it; preserve completed-session index s, retained next tick t+1, RNG, entities, score, counts, deadlines, cause, and every other model field, changing only app_state=EXIT; envelopes use tick=-1 and payload session_index=s; CanonicalSnapshot/session and returned state remain s,t+1 |
| EXIT | none | no call is legal |

Reset clears entities, held input, pending releases, counters, score/counts/cause, next_entity_seq and next_fire_tick; sets committed `difficulty=0`, angle=-90, tick=0 and first deadlines 120 and 1440; expands PCG from `(base_seed+session_index) mod 2^64`. The two expansion transitions consume no gameplay samples. All other lifecycle calls consume no RNG. START->PLAYING never runs tick 0 in that call. Headless and Pygame adapters must preserve this two-call boundary.

Every user-requested START/PLAYING/GAME_OVER exit emits `state_transition.payload.cause=null`; a retained GAME_OVER terminal cause appears only in the returned state/snapshot. Natural PLAYING->GAME_OVER uses the selected TerminalCause. Lifecycle transition and snapshot ordinals are always 0 and 1 when no earlier phase event exists.

Command validation is atomic before mutation. Commands must share the required address, have ordinals exactly 0..n-1, and already be tuple-ordered. Unknown fields/kinds, gaps, duplicate ordinals, duplicate DOWN while held, UP while not held, ENTER during PLAYING, held keys during non-playing, multiple lifecycle actions, or lifecycle action mixed with another command reject the entire trace before run or raise CommandError before changing state. Left and Right may both be held. Live Pygame repeats are filtered before TickCommand construction. F3 is adapter-only and never becomes a TickCommand.

### Exact canonical configuration schema

config/default.json has exactly these top-level keys: cannon, difficulty, entity_caps, geometry, projectile, rng, schema_version, spawn, terminal, timing, viewport. No others are allowed. schema_version is 1. The exhaustive leaves and defaults are:

| JSON path | Exact type/default or rule |
|---|---|
| /viewport/width_px, /height_px, /resizable | int 800, int 600, false |
| /timing/tick_hz, /render_fps_cap, /frame_clamp_ns | 120, 60, 250000000 |
| /cannon/pivot_x_q, /pivot_y_q, /angle_default_deg, /angle_min_deg, /angle_max_deg, /rotation_deg_per_tick, /barrel_length_q, /projectile_origin_q, /next_fire_initial_tick | 26214400, 36175872, -90, -165, -15, 1, 2490368, 2752512, 0 |
| /geometry/ground_y_q, /centerline_x_q, /cannon_half_w_q, /cannon_half_h_q, /cannon_offset_y_q | 36175872, 26214400, 1835008, 786432, 786432 |
| /geometry/projectile_radius_q | 196608 |
| /geometry/helicopter_half_w_q, /helicopter_half_h_q | 2097152, 786432 |
| /geometry/body_half_w_q, /body_half_h_q | 393216, 786432 |
| /geometry/canopy_half_w_q, /canopy_half_h_q, /canopy_offset_y_q | 983040, 393216, -1572864 |
| /geometry/bomber_half_w_q, /bomber_half_h_q | 2359296, 917504 |
| /geometry/bomb_radius_q | 393216 |
| /projectile/speed_q_per_tick, /cooldown_ticks, /lifetime_ticks | 283989, 22, 240 |
| /difficulty/ticks_per_level, /max_level | 7200, 5 |
| /spawn/initial_helicopter_tick, /initial_bomber_tick, /denied_aircraft_retry_ticks | 120, 1440, 60 |
| /spawn/helicopter_interval_ticks | [[384,480],[348,444],[312,408],[276,372],[240,336],[204,300]] |
| /spawn/bomber_interval_ticks | [[2880,3600],[2520,3240],[2160,2880],[1800,2520],[1440,2160],[1200,1920]] |
| /spawn/helicopter_speed_q_per_tick | [49152,53521,57890,62259,66628,70997] |
| /spawn/bomber_speed_q_per_tick | [68267,73728,79189,84651,90112,95573] |
| /spawn/helicopter_lanes_y_q | [4587520,6553600,8519680] |
| /spawn/helicopter_drop_x_px | [160,640] inclusive |
| /spawn/helicopter_drop_numerator | [11,12,13,14,15,16] |
| /spawn/helicopter_drop_denominator | 20 |
| /spawn/helicopter_spawn_x_ltr_q, /spawn_x_rtl_q | -2097153, 54525952 |
| /spawn/bomber_spawn_x_ltr_q, /spawn_x_rtl_q, /bomber_y_q, /bomber_corridor_x_q | -2359297, 54788096, 2621440, [20316160,32112640] |
| /spawn/body_free_fall_q_per_tick, /canopy_descent_q_per_tick, /uncontrolled_fall_q_per_tick, /canopy_open_y_q | 65536, 30037, 120149, 12451840 |
| /spawn/bomb_accel_q_per_tick2 | 1001 |
| /entity_caps/global, /projectile, /helicopter, /parachutist, /bomber, /bomb | 200,60,12,80,4,24 |
| /terminal/side_threshold | 6 |
| /rng/base_seed, /algorithm | uint64 1981, pcg-xsh-rr-64-32-fixed-v1 |

All object keys and array lengths are exact. All fixed defaults above are const in schema; only base_seed may vary at runtime, still uint64. Cross-field checks require min<=max, subtype caps<=global, six-entry level arrays, geometry within signed 63-bit Q, and direction table coverage -165..-15. Any candidate balance change requires governed PRD/RFC revision and new digests.

### Direction schema and normative Q1.30 derivation

data/directions-q30.json is one canonical object with exactly 151 keys, decimal strings "-165" through "-15", each mapped to `[x_q30,y_q30]`. Values are signed 32-bit and keys are contiguous. Runtime trigonometry is forbidden. Every pair is derived by this library-independent exact-rational algorithm, never chosen by a fixture author:

1. `PI_NUM=31415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679`, `PI_DEN=10^100`, `S=2^30`, and for degree `d`, exact rational radians `x=d*PI_NUM/(180*PI_DEN)`. Host pi, floats, Decimal contexts, and trig libraries are forbidden.
2. With unbounded signed integer numerator/positive denominator rational arithmetic, compute exactly 80 terms `k=0..79`: `SIN80=sum((-1)^k*x^(2k+1)/(2k+1)!)` and `COS80=sum((-1)^k*x^(2k)/(2k)!)`. Reduction strategy cannot change the rational value.
3. `round_half_away(n/d)=sign(n)*(abs(n)//d + [2*(abs(n)%d)>=d])`, `d>0`. Store `[round_half_away(COS80(x)*S),round_half_away(SIN80(x)*S)]`.
4. Canonically encode with lexicographic keys, no whitespace, and one LF. Normative length is 4561 bytes and SHA-256 is `215db132f1ff91312085a5a7c0d8116b43730213e8399a72ad13779d183f95a6`.

Required anchors are `-165 -> [-1037154959,-277904834]`, `-90 -> [0,-1073741824]`, and `-15 -> [1037154959,-277904834]`. Every entry must satisfy the exact corruption-check inequality `abs(x_q30*x_q30+y_q30*y_q30-2^60)<=1176729507`; this tolerance does not permit substituting another vector. The maximum is attained at -27. Pair, length, or digest mismatch is CandidateError before initialization.

### Exact trace v1 schema and semantics

schemas/trace-v1.json validates a canonical JSONL stream. Line 1 is exactly one header object with key order v,type,trace_id,session_count:

~~~json
{"v":1,"type":"trace_header","trace_id":"smoke-start-exit-v1","session_count":1}
~~~

Each later line has key order v,type,session_index,tick,ordinal,kind:

~~~json
{"v":1,"type":"command","session_index":0,"tick":-1,"ordinal":0,"kind":"ENTER_DOWN"}
{"v":1,"type":"command","session_index":0,"tick":0,"ordinal":0,"kind":"FIRE_DOWN"}
{"v":1,"type":"command","session_index":0,"tick":22,"ordinal":0,"kind":"FIRE_UP"}
~~~

Header trace_id matches ASCII [a-z0-9][a-z0-9._-]{0,63}; `session_count` is 0..10000 and means exactly the number of accepted ENTER control records, hence the number of sessions entered. It never counts a GAME_OVER exit-only target slot. No candidate/build/config/direction/event digest is stored in the trace: trace identity is input identity, while candidate identity is a separate run manifest and diagnostic projection.

The complete header/command shape is one of these mutually exclusive forms:

- `session_count=0`: exactly one `(0,-1,0,ESC_DOWN|CLOSE)` record and EOF. This is START->EXIT; ENTER and PLAYING commands are forbidden.
- `session_count=N>=1`: exactly one ENTER at `(s,-1,0)` for every entered session `s=0..N-1`. Session 0 ENTER acts in START; every later ENTER is legal only after the preceding session naturally reaches GAME_OVER. PLAYING records for session s follow its ENTER.
- The final command may instead be a sole exit. PLAYING exit is `(N-1,t,0,ESC_DOWN|CLOSE)` at a nonnegative tick. GAME_OVER exit is `(N,-1,0,ESC_DOWN|CLOSE)` in the unused next-session slot and does not increment `session_count`. Either form requires immediate EOF.
- With no explicit final exit, EOF in PLAYING supplies empty command tuples until the PLAYING-call budget is reached; EOF in GAME_OVER is successful natural completion and never synthesizes EXIT, even when fewer PLAYING calls than requested were executed.

PLAYING ticks are 0..9223372036854775807. A trace cannot contain a command at or beyond a tick that the `--ticks` budget cannot execute. Natural GAME_OVER before a requested later PLAYING command, a later ENTER before GAME_OVER, a command after an explicit exit, or any unconsumed command when the budget is exhausted is LifecycleError exit 2.

Records are globally ordered by `(session_index,tick_order,ordinal)`, where `tick_order` maps -1 before 0, and ordinals within an address are exactly 0..n-1. Missing ticks mean no commands, not skipped simulation. Equal-tick commands apply ordinal order. A kind may occur at most once per address. DOWN/UP legality is evaluated across the full trace separately for LEFT, RIGHT, and FIRE and resets at each entered session. Conflicting DOWN+UP for one key in one address, repeat DOWN, orphan UP, commands after a terminal EXIT, unknown/missing/additional fields, duplicate header, blank line, invalid UTF-8/BOM/CRLF, out-of-order record, duplicate record, address gap in ordinals, session gap, overflow, or trailing non-whitespace is TraceError. The parser validates syntax, canonical bytes, declared-session shape, held-key transitions, and static budget bounds for the entire size-bounded stream before `initial_state`; dynamic lifecycle reachability is checked before each `advance`. Rejection emits no gameplay byte, consumes no RNG, creates no temp output, and returns exit 2 with only sanitized record number/error code.

`--ticks=T` is required in headless mode, accepts decimal integers 0..72000000 with no sign or leading zero except `0`, and is a maximum total of PLAYING calls across all sessions; lifecycle calls do not count. The runner consumes the exact command group at the current core address. While PLAYING and below T, if the next group is a future tick in the same session, the next-session control slot, or EOF, it supplies `()` for the current missing tick; it never jumps the core tick. If natural GAME_OVER makes a queued same-session future group unreachable, the run is exit 2. At GAME_OVER the next group must be the exact next-session ENTER/exit slot or EOF. At natural GAME_OVER with EOF it returns 0 immediately with the terminal phase-10 snapshot already emitted and no implicit EXIT record, even before T. At T, success requires no unconsumed command; the current PLAYING/GAME_OVER state is returned as-is and no implicit transition/snapshot is added. Explicit START/PLAYING/GAME_OVER exit returns 0 after its phase-0 snapshot. This is the entire headless completion state machine.

### Canonical event vocabulary, ordering, and payloads

Gameplay JSONL envelope keys are exactly v,tick,phase,ordinal,type,entity_seq,target_seq,payload. v=1. entity_seq and target_seq are integer or null. Every payload includes session_index. Payload keys below are exhaustive and lexicographically encoded:

| type | phase | entity/target | Exact payload keys and values |
|---|---:|---|---|
| state_transition | 0 or 9 | null/null | cause:null or TerminalCause, from:AppState, session_index:int, to:AppState |
| input_changed | 1 | null/null | key:LEFT or RIGHT or FIRE, pressed:bool, session_index |
| projectile_spawned | 1 | projectile/null | pos:[x_q,y_q], session_index, vel:[x_q,y_q] |
| difficulty_changed | 2 | null/null | from:int, session_index, to:int |
| aircraft_spawned | 3 | aircraft/null | direction:enum, kind:HELICOPTER or BOMBER, pos:[x_q,y_q], session_index, vel:[x_q,y_q] |
| spawn_denied | 3 | null/null | kind:PROJECTILE or HELICOPTER or BOMBER, reason:GLOBAL_CAP or SUBTYPE_CAP, retry_tick:int or null, session_index |
| child_spawned | 3 | child/parent | kind:PARACHUTIST or BOMB, pos:[x_q,y_q], session_index, vel:[x_q,y_q] |
| child_release_denied | 3 | null/null | attempt_tick:int, child_type:`parachutist` or `bomb` (lowercase), parent_seq:int, reason:`global_cap` or `subtype_cap`, session_index |
| release_triggered | 4 | parent/null | attempt_tick:int, child_type:PARACHUTIST or BOMB, session_index, trigger_pos:[x_q,y_q] |
| body_state_changed | 4 or 5 | body/projectile-or-null | from:BodyState, reason:CANOPY_OPEN or CANOPY_HIT, session_index, to:BodyState |
| hit_resolved | 5 | projectile/target | score_delta:int, session_index, target_component:BOMB or CANOPY or BODY or HELICOPTER or BOMBER |
| score_changed | 5 | null/null | delta:int, from:int, session_index, to:int |
| cannon_hit | 6 | bomb/null | session_index |
| landing | 7 | body/null | from_count:int, session_index, side:LEFT or RIGHT, to_count:int |
| ground_impact | 7 | entity/null | kind:PARACHUTIST or BOMB, session_index, state:BodyState or null |
| entity_culled | 8 | entity/null | kind:enum, reason:BOUNDS or LIFETIME, session_index |
| terminal_selected | 9 | null/null | cause:TerminalCause, left_count:int, right_count:int, session_index |
| snapshot | 0 or 10 | null/null | exact snapshot object below |

Within a record group, ordinals start at 0 across all events and the snapshot receives the next ordinal. Lifecycle phase-0 state_transition precedes snapshot. PLAYING order is phase, specified pipeline resolution order, then relevant creation sequence. At phase 9, terminal_selected precedes state_transition. No other type or payload key is legal. Null is emitted only where the table permits. A projectile cap denial uses spawn_denied in phase 1 despite the table’s shared schema; scheduled aircraft denials use phase 3. Equal sequence is impossible. Internal `ChildKind.PARACHUTIST` and `ChildKind.BOMB` may remain uppercase, but events-v1 maps only `child_release_denied.payload.child_type` to lowercase `parachutist`/`bomb`; its schema enum and every denial golden use those bytes. Other fields retain the case shown above.

### Exact canonical snapshot serialization

Snapshot payload keys are exactly and lexicographically:
app_state,cannon_angle_deg,denial_counters,difficulty,entities,input_state,left_count,next_entity_seq,next_fire_tick,pending_releases,right_count,rng_state,score,session_index,spawn_deadlines,terminal_cause,tick.

- denial_counters is an object with exact lexicographic keys bomb_subtype_denied,bomber_subtype_denied,global_cap_denied,helicopter_subtype_denied,parachutist_subtype_denied,projectile_subtype_denied.
- input_state keys are fire,left,right.
- spawn_deadlines keys are bomber_tick,helicopter_tick.
- pending release object keys are attempt_tick,child_kind,parent_seq,trigger_x_q,trigger_y_q and array order is the immutable tuple order.
- entities are by seq. Every entity object starts in lexicographic order and uses only its exact union keys:
  - Projectile: age_ticks,kind,pos,seq,vel.
  - Helicopter: age_ticks,direction,kind,lane_y_q,pos,release_status,seq,vel.
  - Parachutist: age_ticks,body_state,kind,pos,seq,vel.
  - Bomber: age_ticks,direction,kind,pos,release_status,seq,vel.
  - Bomb: age_ticks,kind,pos,seq,vel.
- pos/vel are two-element integer arrays. release_status is an object with exact keys child_kind,outcome,status,trigger_x_q,trigger_y_q,attempt_tick; unavailable values are null, status is NONE,ARMED,TRIGGERED,SPENT, and no keys are omitted.
- terminal_cause is null or the enum string. rng_state is uint64. `difficulty` is committed in GameState and never derived from its returned next-tick value. START and reset set 0. A PLAYING call processing `t` has phase 2 compute `required=min(5,t//7200)`, emit `difficulty_changed` iff it differs, and commit it before phases 3–10. Phase-10 snapshot and `snapshot_of(returned_state)` copy that field; incrementing tick to `t+1` never pre-advances it. All other fields project returned state exactly, and exits preserve committed difficulty.

Normative goldens: processing 7199 from difficulty 0 emits no difficulty event and returns/snapshots `tick=7200,difficulty=0`; snapshot_of is identical. Processing 7200 emits 0->1 in phase 2 and returns/snapshots `tick=7201,difficulty=1`. The same before/at rule applies at 14399/14400, 21599/21600, 28799/28800, and 35999/36000; later ticks retain 5. Terminal at 7199 freezes GAME_OVER `tick=7200,difficulty=0`; terminal at 7200 freezes `tick=7201,difficulty=1`; restart resets 0. No unprocessed boundary may appear at its next level.

CanonicalSnapshot has no diagnostic_view, wall time, FPS, clamped time, display, writer, build, trace, manifest, or candidate field. DiagnosticProjection has no canonical gameplay encoder. encode_snapshot accepts only CanonicalSnapshot; passing DiagnosticProjection is a type/runtime error. A required invariance test mutates every diagnostic field and proves identical gameplay bytes.

### Candidate identity and run provenance

CandidateIdentity is a separate diagnostic/run-manifest object with exact keys acceptance_manifest_id,build_digest,config_digest,direction_digest,event_schema_digest,fixture_manifest_digest,prng_id,snapshot_schema_digest,trace_digest,trace_schema_digest. It never appears in gameplay events/snapshots. The run manifest binds one candidate to one trace and raw gameplay digest. Same-candidate claims compare candidate identity first and gameplay bytes second; changing any candidate member invalidates evidence without altering the event schema.

### Exact noncanonical DiagnosticProjection and summary

`diagnostics.py` is standard-library-only. It may import immutable model types but never Pygame; cli.py, headless.py, and app.py may import it. It owns DiagnosticProjection construction, the diagnostic-summary schema/encoder, and sanitized error-record construction. cli.py alone owns process status/stderr. app.py supplies interactive clock/render measurements; headless.py supplies run/model/event aggregates. Diagnostics never enter the gameplay encoder or core.

The single LF-terminated diagnostic-summary object is noncanonical gameplay data but has fixed exhaustive key order: `v,type,mode,base_seed,session_index,effective_session_seed,prng_id,config_digest,direction_digest,event_schema_digest,build_digest,build_revision,acceptance_manifest_id,current_tick,simulation_time_units,difficulty,spawn_deadlines,pending_release_count,score,left_count,right_count,last_terminal_cause,current_counts,peak_counts,denial_counters,child_release_denied_totals,culls,error_count,raw_elapsed_ns,accepted_elapsed_units,clamped_ns,clamp_count,rendered_frames,fps_milli,rolling_fps_milli,average_fps_milli,ordered_event_linkage,candidate_identity`.

- `v=1`, type is `diagnostic_summary`, mode is interactive/headless, digests are lowercase SHA-256, and `effective_session_seed=(base_seed+session_index) mod 2^64` for an entered/retained session, null only for START-origin exit before ENTER.
- Current tick, committed difficulty, deadlines, pending count, score, side counts, terminal cause, entity counts, denials, culls, and error count come from final immutable state plus immutable event aggregates. `simulation_time_units=completed_PLAYING_calls*1000000000` across entered sessions and is never wall time.
- current_counts/peak_counts keys are bomb,bomber,helicopter,parachutist,projectile,total. denial_counters has all six GameState keys. child_release_denied_totals keys are bomb_global_cap,bomb_subtype_cap,parachutist_global_cap,parachutist_subtype_cap and derive only from lowercase denial events. culls has those five entity keys plus total. spawn_deadlines has bomber_tick,helicopter_tick. All counts are nonnegative integers.
- `ordered_event_linkage` has keys first,last,order,record_count,source,stream_sha256. source is `gameplay_jsonl`, order is `emission`, count is complete canonical records, and stream_sha256 equals gameplay_stream_digest. first/last are null when empty or EventLink objects with keys entity_seq,ordinal,phase,raw_record_sha256,session_index,target_seq,tick,type. This explicitly binds every ordered event and its exact bytes to the canonical stream without duplicating or redefining it.
- Interactive raw_elapsed_ns, accepted_elapsed_units, clamped_ns, clamp_count, rendered_frames and FPS milli fields are nonnegative integers. In headless all eight are exactly JSON null—never 0, NaN, omitted, or synthesized—because no rendered accumulator exists. Every other field remains required in headless.
- candidate_identity uses its exact schema. Summary fixtures cover START exit, natural GAME_OVER, budget, restart, rebase, and Pygame-absent headless output. Diagnostic mutation cannot change gameplay bytes.

### Exact control, rejection, and golden bytes

The three trace example lines above, including LF after each, are normative bytes. The following event is normative UTF-8 bytes plus LF:

~~~json
{"v":1,"tick":-1,"phase":0,"ordinal":0,"type":"state_transition","entity_seq":null,"target_seq":null,"payload":{"cause":null,"from":"START","session_index":0,"to":"PLAYING"}}
~~~

For default config, these two START->EXIT lines are normative UTF-8 bytes, each followed by one LF, for both the ESC_DOWN and CLOSE input fixtures (the command kind does not appear in gameplay output):

~~~json
{"v":1,"tick":-1,"phase":0,"ordinal":0,"type":"state_transition","entity_seq":null,"target_seq":null,"payload":{"cause":null,"from":"START","session_index":0,"to":"EXIT"}}
{"v":1,"tick":-1,"phase":0,"ordinal":1,"type":"snapshot","entity_seq":null,"target_seq":null,"payload":{"app_state":"EXIT","cannon_angle_deg":-90,"denial_counters":{"bomb_subtype_denied":0,"bomber_subtype_denied":0,"global_cap_denied":0,"helicopter_subtype_denied":0,"parachutist_subtype_denied":0,"projectile_subtype_denied":0},"difficulty":0,"entities":[],"input_state":{"fire":false,"left":false,"right":false},"left_count":0,"next_entity_seq":0,"next_fire_tick":0,"pending_releases":[],"right_count":0,"rng_state":0,"score":0,"session_index":0,"spawn_deadlines":{"bomber_tick":1440,"helicopter_tick":120},"terminal_cause":null,"tick":-1}}
~~~

The accepted START->EXIT ESC trace is exactly these two LF-terminated lines; replacing only `ESC_DOWN` with `CLOSE` is the second accepted fixture:

~~~json
{"v":1,"type":"trace_header","trace_id":"start-exit-esc-v1","session_count":0}
{"v":1,"type":"command","session_index":0,"tick":-1,"ordinal":0,"kind":"ESC_DOWN"}
~~~

The exact rejected neighbor changes only `session_count` from 0 to 1 and yields `TRACE_SESSION_COUNT_MISMATCH` at record 1 before output. Another exact rejected neighbor changes only the command to ENTER_DOWN while retaining 0 and yields the same code at record 1. Error fixtures assert the sanitized error code and record number, never echo source bytes.

Before coder Green, an independent non-coder must also freeze exact raw JSONL bytes and SHA-256 for every remaining control result, not merely schema-shaped examples:

- START ENTER under default config, including expanded `rng_state=10103668100681665643`, state-transition and snapshot bytes;
- PLAYING exit by ESC and CLOSE from a constructed session-0 tick-0 state and a non-empty later-tick state, proving envelope/CanonicalSnapshot/returned-state tick and field preservation;
- natural terminal for each cause, then GAME_OVER exit by ESC and CLOSE, proving command target session `s+1`, envelope tick -1, payload/snapshot session s, retained canonical tick t+1, and complete retained fields;
- GAME_OVER restart followed by tick 0; repeat Enter, mixed lifecycle/held controls, multiple exits, and invalid ordinal groups;
- accepted START->EXIT, one-session EOF-in-PLAYING, natural-GAME_OVER EOF, GAME_OVER restart, PLAYING exit, GAME_OVER exit, and two-session trace files plus every corresponding rejected neighbor.

The fixture manifest names these byte files individually, records derivation inputs and independent reviewer, and binds their lowercase SHA-256. A coder-generated byte, wildcard assertion, semantic JSON comparison, or fixture that omits either transition or snapshot is inadmissible.

The following inputs must reject before gameplay output: a second header; CRLF; command ordinal 1 without 0; FIRE_UP before FIRE_DOWN; ENTER_DOWN at PLAYING tick 0; both ESC_DOWN and CLOSE in one address; lifecycle plus held command; session 2 before session 1; `session_count` unequal to ENTER count; `session_count=1` START exit; `session_count=0` ENTER; final GAME_OVER exit incorrectly counted as a session; natural terminal followed by absent required next-session ENTER but later PLAYING data; PLAYING data beyond `--ticks`; unknown key x; duplicate JSON key kind; command after EXIT; noncanonical Unicode escape for an otherwise literal non-ASCII character. Golden files include these exact bytes and error codes plus the complete terminal snapshot bytes.

### PCG and numeric primitives

The PCG transition, seed expansion, bounded rejection, inclusive range mapping, round-half-away, Q16/Q1.30 multiply, aircraft sampling call order, and zero-draw denial semantics are exactly those in active PRD-001. The implementation uses:

~~~text
ROUND_HALF_AWAY(num,den): den>0; sign(num)*(abs(num)//den + [2*(abs(num)%den)>=den])
NEXT(state): old=state; state=(old*6364136223846793005+1442695040888963407) mod 2^64;
 x=(((old>>18) xor old)>>27)&0xffffffff; rot=(old>>59)&31;
 out=((x>>rot)|(x<<((-rot)&31)))&0xffffffff
BOUNDED(n): threshold=(2^32-n) mod n; consume until r>=threshold; return r mod n
~~~

### Exact live clock and input mapping

The interactive adapter owns `LiveClock(epoch_ns,previous_ns,accepted_elapsed_units,accumulator_units,clamped_ns,clamp_count)` and a buffer keyed by `(session_index,tick)`. Projected held latches begin false; buffered held state is the immutable ordered DOWN/UP edges not yet supplied to advance.

- Use only time.monotonic_ns. In PLAYING, sample now, compute raw=max(0,now-previous), accepted=min(raw,250000000), set previous=now, add accepted*120 to accepted elapsed and accumulator, add raw-accepted to clamped_ns, and increment clamp_count iff raw exceeds the clamp. One tick boundary is 1000000000 units.
- Sample `transition_poll_ns=time.monotonic_ns` once immediately before pygame.event.get. Every event in that poll gets the current accepted units and tie key `(capture_units,queue_index,normalized_subindex)`; SDL timestamps are ignored and one observed immutable state governs the poll.
- On accepted START->PLAYING or GAME_OVER->PLAYING Enter, first complete advance, then atomically set epoch_ns=previous_ns=transition_poll_ns and accepted_elapsed_units=accumulator_units=clamped_ns=clamp_count=0. Discard the transition-frame delta (accepted and clamped), all pre-session/GAME_OVER dwell and render debt. Clear every command buffer entry and set projected Left/Right/Fire latches false. Held edges in that poll are discarded; a physical held key stays logically up until a later nonrepeat DOWN, and orphan UP is filtered. The next loop/poll is the first source of new-session elapsed time. START->PLAYING still runs no tick 0.
- START/GAME_OVER/PLAYING exit and natural GAME_OVER clear pending buffers. F3 remains diagnostic and cannot affect rebase, latch, buffer, or ordinal state.
- PLAYING assignment is `(u+999999999)//1000000000`, clamped upward to current unprocessed state.tick if late. A 300 ms in-session stall accepts 250 ms, adds 30000000000 units, clamps 50000000 ns, maps an event to tick 30, and runs ticks 0..29 empty. Boundaries are B-1->k, B->k, B+1->k+1; u=0->0.
- START targets `(0,-1)` and GAME_OVER `(s+1,-1)` independent of clock. First nonrepeat Enter/Esc/QUIT wins ordinal 0 and all other core events are discarded. In PLAYING first Esc/QUIT replaces poll held edges and same-address buffered held edges. Otherwise normalize Left/Right/Space against projected latches, preserve tie order, and renumber the complete address group 0..n-1. Future groups wait while earlier current ticks receive empty tuples.
- Required dwell vector: pre-session previous 1000000000, transition poll 6000000000, raw 5000000000, accepted 250000000, clamped 4750000000. Enter yields new epoch=previous=6000000000 and accepted=accumulator=clamped=clamp_count=0, empty buffer, false latches; a next poll at the same timestamp maps u=0/tick 0 with no catch-up.
- Required clamped/restart vector: in-session previous 10000000000 and now/poll 10300000000 adds exactly 30000000000 units, clamps 50000000 ns, maps tick 30 and catches up 0..29 empty. After terminal plus any GAME_OVER dwell/clamped delta, restart poll at R rebases epoch=previous=R and zeros clock, buffer, and latches; next session again begins u=0/tick 0. Existing mixed-poll, multiple-exit, 999999999/1000000000/1000000001, target-session, late, and live-to-trace vectors remain mandatory.

### PLAYING phase pseudocode

~~~text
ADVANCE(S,COMMANDS,C):
  validate whole command group atomically
  if S is EXIT: raise LifecycleError
  if S is START and exit: return replace(S,app_state=EXIT), phase-0/-1 events/snapshot
  if S is START and ENTER: reset/expand session 0; phase-0/-1 events/snapshot
  if S is GAME_OVER and exit at (S.session+1,-1):
      return replace(S,app_state=EXIT), phase-0/-1 envelope, retained-state snapshot
  if S is GAME_OVER and ENTER at (S.session+1,-1): reset/expand next session
  if S is PLAYING and exit at (S.session,S.tick):
      return replace(S,app_state=EXIT), phase-0/current-tick events/snapshot
  B = private mutable builder copied from S; E = ordered event builder
  P1 input/fire; P2 commit difficulty=min(5,S.tick//7200), emit change, then timers;
  P3 scheduled spawns then pending releases;
  P4 movement/triggers/canopy; P5 projectile collisions; P6 bomb/cannon;
  P7 bodies then bombs ground; P8 commit/cull; P9 terminal; P10 freeze/encode
  freeze fresh GameState, GameEvents and CanonicalSnapshot
  return StepResult

HEADLESS(TRACE,T,C):
  validate complete trace/header/static budget/resources before output setup
  S = initial_state(C); played = 0; cursor = first command group
  loop:
    if cursor addresses current lifecycle slot: R = advance(S,group,C); emit(R)
    else if S is PLAYING and played < T and cursor addresses current slot:
        R = advance(S,group,C); emit(R)
    else if S is PLAYING and played < T and cursor is future-current-session,
            next-session-control, or EOF: R = advance(S,(),C); emit(R)
    else if S is GAME_OVER and cursor is EOF: return success without implicit EXIT
    else if played == T and cursor is EOF: return success without implicit transition
    else: raise LifecycleError
    if call began PLAYING: played += 1
    S = R.state
    if S is EXIT: require EOF; return success

NORMALIZE_LIVE(OBSERVED_STATE,POLL,U,BUFFER):
  apply F3 diagnostically
  if START/GAME_OVER: choose first nonrepeat lifecycle edge; discard other core events;
                      emit target-session/-1/ordinal-0 or nothing
  if PLAYING and poll has exit: replace same-address pending held group with first exit/ordinal-0
  if PLAYING otherwise: filter held transitions against projected latch;
                        assign ceil(U/1e9), clamp late, stable ordinals
  if EXIT: emit nothing
~~~

Detailed movement, cap, collision, score, crossing, RNG, and terminal rules are exactly PRD-001. Global cap precedes subtype cap. Aircraft denial consumes no draw and retries at t+60. Child denial consumes no draw and never retries. Projectile priority is Bomb, Canopy, Body, Helicopter, Bomber then seq. Terminal priority is BOMB, LEFT_OVERRUN, RIGHT_OVERRUN.

## SPARC — Architecture

### C4 Level 1 — Context

~~~mermaid
C4Context
  title Operation Skyshield Context
  Person(player, "Keyboard player", "Plays local game")
  Person(tester, "Independent tester", "Runs trace and acceptance protocols")
  System(game, "Operation Skyshield", "Offline deterministic desktop executable and headless mode")
  System_Ext(os, "OS plus SDL/Pygame", "Interactive input, monotonic clock, display")
  Rel(player, game, "Keyboard and visual UI")
  Rel(tester, game, "Local artifacts and CLI; receives gameplay and diagnostics")
  Rel(game, os, "Interactive mode only")
~~~

### C4 Level 2 — Containers

~~~mermaid
C4Container
  title Operation Skyshield Containers
  Person(player, "Player")
  Person(tester, "Tester")
  Container(exe, "Operation Skyshield executable", "CPython package", "CLI, lifecycle, core, headless and optional Pygame adapters")
  ContainerDb(store, "Canonical local artifact store", "Package resources", "Config, directions, schemas, fixtures, manifests, licenses")
  System_Ext(os, "OS plus SDL/Pygame", "Interactive clock, event queue, display")
  Rel(player, exe, "Keyboard/window input and rendered output")
  Rel(tester, exe, "CLI trace/config selection")
  Rel(exe, store, "Read, validate, digest; no mutation")
  Rel(exe, os, "Interactive adapter only")
  Rel(exe, tester, "Canonical gameplay, diagnostics, exit status")
~~~

There is one deployable executable, not four independently deployable module containers. The artifact store is local, read-only at runtime, and untrusted until validation.

### C4 Level 3 — Components and flows

~~~mermaid
flowchart LR
  CLI["CLI and single error owner"] --> CFG["Config/resource validator"]
  CLI --> HEAD["Headless runner"]
  CLI --> APP["Pygame app/clock"]
  STORE["Canonical artifact store"] --> CFG
  STORE --> TRACE["Stdlib trace parser"]
  STORE --> EVT["Schema/encoder"]
  HEAD --> TRACE
  HEAD --> SIM["Lifecycle plus ten-phase simulation"]
  APP --> PIN["Pygame input adapter"]
  PIN --> SIM
  CFG --> SIM
  SIM --> EVT
  SIM --> SNAP["CanonicalSnapshot"]
  EVT --> OUT["Atomic gameplay writer"]
  SNAP --> OUT
  SNAP --> RENDER["Pygame renderer"]
  APP --> DIAG["DiagnosticProjection"]
  SIM -. "typed validation or invariant error" .-> CLI
  TRACE -. "TraceError" .-> CLI
  OUT -. "OutputError" .-> CLI
  CLI --> STDERR["One sanitized diagnostic error attempt"]
~~~

### Exact production module boundary

Production comprises exactly 15 Python modules:

1. __main__.py — invokes cli.main only.
2. cli.py — arguments, mode selection, single exception/error/exit owner.
3. app.py — Pygame loop, accumulator, live lifecycle orchestration.
4. config.py — strict resources, config and digest validation.
5. fixed.py — Q conversions, multiply, rounding, geometry primitives.
6. rng.py — PCG and integer sampling.
7. model.py — all immutable enums, unions, state, commands, snapshots.
8. collision.py — pure inclusive overlaps/crossings.
9. events.py — event vocabulary, schema validation, canonical encoding/writer protocol.
10. simulation.py — sole lifecycle and ten-phase owner.
11. input_trace.py — standard-library-only trace parsing/validation.
12. input_pygame.py — Pygame-only polling, normalization, clock assignment.
13. render.py — Pygame snapshot-only renderer.
14. diagnostics.py — standard-library-only immutable projection, exhaustive noncanonical summary, ordered-event linkage, and sanitized error-record construction; legal from cli, headless, and app.
15. headless.py — standard-library-only runner using input_trace and core.

Dependencies: __main__ -> cli. cli imports standard-library-only config/diagnostics and lazily imports app only for interactive or headless for headless. Headless selection never imports app,input_pygame,render,pygame. headless -> input_trace,simulation,events,config,model,diagnostics. app -> input_pygame,simulation,render,diagnostics. diagnostics -> model plus standard-library JSON/hash only and never imports any Pygame adapter. simulation -> model,fixed,rng,collision,events,config. events/config/input_trace/diagnostics and core are standard-library-only. Pygame imports are permitted only in app,input_pygame,render below the headless dispatch seam.

Mandatory subprocess proof runs in an environment with an import hook that raises on module name pygame and with Pygame uninstalled:
python -I -m operation_skyshield --headless --config ... --trace ... --ticks ...
It must exit 0, produce golden gameplay plus the exact headless summary with interactive-only values null, and sys.modules must contain no pygame prefix. A second import-only subprocess imports operation_skyshield.headless,input_trace,simulation,diagnostics and asserts the same. Both run with Pygame absent and an import hook rejecting every pygame prefix.

## Exact CLI grammar and resource/output ownership

The public grammar is exhaustive; no environment variable, cwd probe, implicit positional argument, stdin input, abbreviated long option, combined short option, or unlisted flag changes it:

~~~text
python -I -m operation_skyshield
  [--interactive | --headless]
  [--config PATH]
  [--directions PATH]
  [--release-manifest PATH]
  [--gameplay-output DEST]
  [--diagnostic-summary DEST]
  [--overwrite]
  [--trace PATH --ticks T]

python -I -m operation_skyshield --help
python -I -m operation_skyshield --version
~~~

- `--interactive` and `--headless` are mutually exclusive; omission selects interactive. `--trace` and `--ticks` are required exactly once in headless and forbidden in interactive. Every other option occurs at most once. `--help` and `--version` are standalone, write one LF-terminated text response to stdout, and return 0; version v1 bytes are exactly `operation-skyshield 1.0.0\n`, help bytes are independently frozen before Green, and combining either with another token is CLI error 2.
- PATH and DEST are nonempty UTF-8 argument strings without NUL. `--trace` is a required external regular-file path and never `-`. Omitted config, directions, and release manifest select, respectively, packaged `config/default.json`, `data/directions-q30.json`, and `manifests/release-v1.json` via `importlib.resources`; a supplied flag selects only that external file. Trace/event/snapshot schemas, fixture manifest, asset manifest, and licenses are always the exact package resources bound by the selected release manifest and have no CLI override. External config/directions/release bytes receive the same size, canonical, schema, and digest checks as packaged bytes; there is no fallback after a supplied path fails.
- `--gameplay-output DEST` selects the canonical gameplay JSONL sink. DEST `-` means stdout. Its mode-dependent default is `-` in headless and no gameplay sink in interactive. `--diagnostic-summary DEST` is optional in both modes, has no default sink, and writes exactly one noncanonical diagnostic JSONL record after run finalization when validated setup reached sink creation and the sink remains writable; CLI/resource/trace rejection produces no summary. F3 is only the interactive overlay and does not create a summary sink.
- At most one selected sink may be `-`. Stdout belongs exclusively to that sink; stderr belongs exclusively to cli.py's at-most-one sanitized error record. Help/version own stdout only in their standalone invocations. No progress, banner, path, gameplay record, diagnostic record, traceback, or argparse usage text is written elsewhere.
- `--overwrite` is forbidden unless at least one DEST is a file. Without it, any existing output target is CLI error 2 before initialization. With it, only an existing regular file may be replaced; directories, symlinks, devices, sockets, and other special files reject. A new target is allowed with or without it. Each output target must have an existing directory parent.
- After absolute lexical normalization, output targets must be distinct from one another and from every supplied external input; for existing paths, `os.path.samefile`/device-inode equality is also rejected. Packaged resources cannot be output targets. Input symlinks may resolve only to regular files, but any equality with an output after resolution rejects. Collision is exit 2 before opening a temp or emitting gameplay.
- Parsing, path-collision checks, full trace validation, all selected resources, schemas, manifests, and digests complete before `initial_state`, stdout gameplay, or output-temp creation. `T` uses the exact decimal/range grammar in the trace section. Unknown option, positional token, missing value, duplicate option, invalid mode pairing, and invalid path are exit 2.

File sinks use unique sibling temps opened with exclusive create and mode 0600. Existing targets are never truncated. Records are encoded wholly, then written sequentially. On successful simulation, gameplay temp is flush/fsync/closed; requested diagnostic summary is then generated and its temp flush/fsync/closed; replacements occur gameplay first, diagnostic second, followed by each parent-directory fsync. Thus cross-file replacement is ordered but not transactional: a later diagnostic failure may leave a successfully replaced gameplay file and still returns 4. Without `--overwrite`, the final replacement uses a no-clobber operation; a race-created target is exit 4. Temp cleanup targets only the exact created sibling paths.

For gameplay stdout, each complete LF record is one writer operation loop. BrokenPipe before one complete record is exit 4; after at least one complete LF record it stops simulation immediately, attempts no diagnostic summary, suppresses the sanitized stderr error, closes stdout best-effort, and returns 0. Any other stdout error is exit 4. BrokenPipe or any failure on diagnostic-summary stdout is exit 4. File sink failures are always exit 4. These rules, the lifecycle completion rules, and the exit table below are the sole process-status mapping.

## Packaging, resources, locking, and licenses

- pyproject.toml uses build backend setuptools.build_meta with exactly pinned build requirements setuptools==75.8.0 and wheel==0.45.1. Runtime dependency is pygame==2.6.1; headless tests may install the wheel with --no-deps.
- Package data lives under src/operation_skyshield/resources/{config,data,schemas,fixtures,manifests,licenses}. Runtime defaults resolve only with importlib.resources.files("operation_skyshield.resources"), never cwd or repository-relative paths. Explicit CLI paths are copied/validated as external untrusted bytes.
- Source-checkout commands first install editable with python -m pip install --no-deps -e .; installed proof builds a wheel with python -m build --no-isolation, installs it into a clean environment, and compares resource bytes/digests and headless output to editable mode.
- requirements.lock is generated only by the documented CPython 3.12 lock command using pip-tools==7.4.1 with hashes and verified by python -m pip install --require-hashes -r requirements.lock. The lock, wheel, pyproject, and build digest procedure are frozen before Prove. No mutable version range is accepted.
- manifests/assets-v1.json has exact top-level keys font_assets,graphic_assets,sound_assets,version. Every entry has author,created_or_acquired_at,license_path,path,required_attribution,reviewer_result,sha256,source,spdx_id. Entries sort by path. sound_assets is exactly [] unless governed audio is added.
- manifests/release-v1.json binds build, lock, resource, schema, fixture, asset, Python, Pygame, SDL, OS, architecture, display, timestamp, and Evidence identifiers. Source and wheel resource digests must match.
- Optional sound is absent for MVP. System font use still requires a manifest row with family, OS baseline, system-use basis, and fallback. Missing/unlicensed resources are fatal candidate errors.

## Oracle freeze gate before coder Green

Before any implementation Green change, a non-coder reviewer must independently derive and check in immutable fixture constants and a fixture-manifest containing exact lowercase SHA-256 values for:

- PCG seed expansion, first outputs for seeds 0,1,1981,2^64-1, a bounded-rejection raw sequence, and inclusive endpoint mappings;
- round-half-away sign/tie vectors, Q16 conversion, Q1.30 multiply, projectile direction/origin vectors;
- complete directions-q30 bytes from the exact 80-term rational algorithm, 4561-byte digest, three anchors, and tolerance 1176729507;
- config-v1, trace-v1, events-v1, and snapshot-v1 schema bytes;
- valid/invalid trace fixtures, multi-command/equal-tick and multi-session traces;
- accepted and rejected trace-header/session-count fixtures, START->EXIT, natural-GAME_OVER EOF, restart, PLAYING-exit, GAME_OVER-exit, budget-exhaustion, and unreachable-session traces;
- every event type; exact transition plus snapshot bytes for START ENTER, both START exit origins, PLAYING ESC/CLOSE at tick 0 and a later non-empty tick, all three natural terminal causes, both GAME_OVER exit origins, and GAME_OVER restart; and a full replay JSONL;
- every state-aware live normalization vector, including mixed poll, repeat, multiple exit, buffered-held replacement, target-session `-1`, ordinals, and live-to-trace byte equality;
- CLI help/version bytes, every valid mode/default/output combination, every mutual-exclusion/path-collision rejection, stdout/file/diagnostic ownership, both BrokenPipe branches, no-clobber/overwrite races, atomic ordering, cleanup, sanitized stderr, and exit-code fixtures.

The manifest records fixture path,digest,derivation_method,independent_reviewer,reviewed_at and schema version, sorted by path. No placeholder, digest computed from implementation output, or coder-authored expected value unlocks Green. Coder tests must compare to these constants verbatim. If any digest is unavailable or changes, Phase 0 remains Red and build readiness is false.

## Error handling, output, backpressure, and cleanup

cli.py is the only owner that converts exceptions to process status and emits at most one sanitized error record. No lower layer writes stderr or exits.

| Exit | Meaning |
|---:|---|
| 0 | clean Esc/CLOSE, completed headless run, or BrokenPipe only when stdout consumer closed after at least one complete LF record |
| 1 | invariant violation or unexpected internal fault |
| 2 | CLI, config, trace, lifecycle-command, size, or schema validation error |
| 3 | candidate/resource/digest/manifest mismatch |
| 4 | required output or diagnostic-summary sink failure, including disk full, permission, fsync, atomic replace, or stdout failure before one full record |

Exit precedence is the first primary failure in execution order. CLI/resource/trace validation happens before sinks and therefore returns 2 or 3 with no diagnostic summary; candidate mismatch is 3 even if the optional stderr attempt fails. After execution begins, an invariant/internal failure fixes status 1 and an output failure fixes status 4; a requested file diagnostic summary is attempted only when its temp was successfully opened during validated setup, and failure while reporting an already-fixed status cannot replace that earlier primary status. On an otherwise successful run, diagnostic-summary failure is primary exit 4. The gameplay-stdout BrokenPipe clean-success exception above suppresses all later output and error attempts.

Errors never enter gameplay JSONL. The one stderr attempt is one noncanonical UTF-8 JSONL record with keys in exact order `error_code,exception_class,record_index,stage,tick`; `record_index` is the one-based trace record for TraceError and null otherwise, `tick` is the current core tick after initialization and null before it, and all other values are closed sanitized enum strings. No value contains input text, path, exception message, or stack. Failure of stderr is ignored and cannot replace the primary exit.

File gameplay output is synchronous and bounded-memory. It writes a unique sibling temp opened exclusively, one complete record at a time; write/flush errors stop simulation. On success flush, os.fsync(file), close, os.replace(temp,target), then fsync parent directory when supported. Only EINVAL or ENOTSUP on parent-directory fsync is a nonfatal diagnostic flag. On any earlier failure close and unlink only the validated temp path; never replace target. No partial target is accepted. Diagnostic summary uses its own atomic writer and failure is exit 4. Interactive gameplay logging uses a bounded queue of 1024 complete records; when full, simulation/render pauses and drains synchronously, never drops/reorders records. If no progress for 2 seconds monotonic time, exit 4. Diagnostics overlay failures are internal exit 1; optional on-screen display cannot swallow core errors.

## Performance and resource budgets

- Hard entities <=200 and subtype caps are invariant checks every phase.
- Core benchmark fixture saturates 60 projectiles,12 helicopters,80 bodies,4 bombers,24 bombs plus 20 pending releases and constructs worst-case inclusive overlap candidates. On each M1-M3 release manifest, advance p99 <=4.0 ms and max <=8.0 ms over 100,000 measured ticks after 5,000 warm-up ticks.
- Interactive 60 FPS frame budget is 16.667 ms: simulation catch-up plus input <=8.0 ms for an ordinary two-tick frame, render <=6.0 ms, diagnostics/writer enqueue <=2.0 ms; p99 total <=16.0 ms and PRD average >=58 FPS over 10 minutes. Thirty-tick clamp catch-up may miss a render but must remain bounded.
- Headless 72,000-tick stress peak resident-set growth after warm-up <=32 MiB excluding interpreter startup and output file cache. Output is streaming; no full stream retention.
- Benchmarks record exact candidate/manifest, warm-up, sample count, p50/p95/p99/max, entity mix, output mode, and raw digest. Performance values are diagnostic only and never enter CanonicalSnapshot/events.
- Collision remains deterministic even if indexed: any optimization must reconstruct the same priority/seq candidate list and pass parity fixtures.

## Options Considered

| Option | Verdict | Reason |
|---|---|---|
| One total immutable lifecycle core plus split adapters | Chosen | One executable semantic seam, byte-identical headless/live replay, enforceable SDL isolation |
| Separate lifecycle transition and PLAYING step | Rejected | Splits ownership and loses transition event/snapshot/reset semantics |
| Mixed Pygame/trace input module | Rejected | Makes a Pygame-free headless import depend on convention |
| Diagnostic fields inside canonical snapshot | Rejected | Permits wall-clock/render state to contaminate gameplay bytes |
| Mutable state object or ECS/framework | Rejected | Weakens phase/RNG/order auditability and adds unnecessary dependency semantics |

## Invariants

- initial_state, advance, and snapshot_of are the only public lifecycle/model transition seams.
- START/GAME_OVER control uses target-session tick -1; ENTER transition and PLAYING tick 0 are separate calls. Exit-only target slots never create or count a session.
- EXIT preserves the origin state except app_state: START origin remains session 0/tick -1/rng sentinel 0; PLAYING origin retains current address; GAME_OVER origin retains completed session/tick/model although its envelope address is next-session/-1.
- Every PLAYING tick executes phases 1..10 once, commits difficulty only in phase 2 from the processed tick, and publishes one diagnostic-free CanonicalSnapshot; returned next tick never pre-advances level.
- Public state, events, payloads, and snapshots are deeply immutable and never alias mutable input/builders.
- Headless transitive imports, including diagnostics/summary, are standard-library-only and never import Pygame.
- Gameplay uses integers and explicit PCG state only; denials, lifecycle, render, diagnostics and errors consume no RNG.
- Trace `session_count` equals accepted ENTER/session creations; headless natural GAME_OVER EOF is successful early completion without implicit EXIT. Trace identity and CandidateIdentity remain separate; neither candidate nor diagnostics enters gameplay bytes.
- Live normalization is state-aware and deterministic; accepted Enter fully rebases epoch/previous to its poll timestamp and zeros elapsed, accumulator, clamp, buffers, and latches.
- The exhaustive CLI grammar, packaged/external resource selection, sink ownership, collisions, overwrite/no-clobber, BrokenPipe, atomic ordering, and exit precedence admit no adapter defaults.
- Canonical protocols reject before output/mutation/RNG and never silently normalize.
- cli.py alone owns stderr and exit mapping; canonical records are never dropped, reordered, or partially committed.
- No coder Green begins before independent exact constants, bytes, provenance and digests are frozen.

## Rollback Plan

On lifecycle, replay, schema, alias, Pygame-import, output-integrity, or budget failure, withdraw the candidate tuple; restore the last passing code, config, directions, schemas, fixtures, lock, and manifests as one unit; verify raw resource digests; rerun frozen unit/golden plus affected manifested checks; and require a governed RFC/ADR revision before changing any decision. There is no service or user-data migration. Blast radius is the 15 production modules, canonical resources, packaging/lock metadata, and mirrored tests.

## SPARC — Refinement and sequencing

### Phase 0 — Independently frozen contracts (Red only)

- Freeze schemas, exact bytes, reviewed constants, fixture digests, packaging/resource rules, asset/license manifest, and dependency/import tests.
- All golden tests must fail only because implementation is absent. No coder may generate expected bytes.

### Phase 1 — Immutable primitives and lifecycle

- Green fixed/rng/model/config and deep immutability tests.
- Green initial_state/advance lifecycle control slots, reset, command validation, snapshots, and exact events.

### Phase 2 — Ten-phase core

- Green phases 1..10, spawn/RNG/cap/release/collision/terminal fixtures.
- Refactor only behind frozen parity.

### Phase 3 — Headless proof seam

- Green input_trace, event writer, headless multi-session replay, Pygame-absent subprocess, source-vs-wheel resource equality.

### Phase 4 — Pygame adapters

- Green integer clock vectors, live/trace command equivalence, renderer, UI, diagnostic separation/backpressure.

### Phase 5 — Delivery hardening and independent Prove

- Run AC-01..13 seams, stress, M1-M3 manifests, accessibility, privacy, provenance, 100 seeds, and learnability under independent roles.

## Test architecture and acceptance mapping

- Lifecycle: every call-table row and exit origin, exact initial START fields/pre-seed sentinel, invalid group, transition/snapshot envelope versus canonical tick, `snapshot_of` equality, terminal freeze, restart seed/reset, multi-session trace.
- Protocol: independent byte goldens for every control/exit origin and event/payload/entity union/null/Unicode/LF; accepted/rejected header/session-count shapes; natural GAME_OVER EOF, zero-tick, budget exhaustion, unreachable restart; schemas, output failure, atomic cleanup.
- Immutability: alias attacks against loader inputs, old/new states, events, snapshots, nested payloads; equality/hash/encoding stability.
- Numeric/RNG: independent PCG/Q/direction constants, rejected draws, exact admitted-spawn call order, zero-draw denial.
- Core: all PRD AC-03..09B cases plus committed-difficulty 7199/7200/later/terminal goldens and snapshot_of equality.
- Boundary: static imports plus Pygame-uninstalled headless subprocess and sys.modules assertion.
- Clock/input: boundaries, dwell and clamped-stall rebases; target-session -1; mixed poll, held filtering, repeat/multiple exit, buffered replacement/latch reset/ordinals; replay parity.
- CLI: exhaustive grammar/mode/default/resource matrix; duplicate/unknown/positional flags; stdout ownership; path alias/collision and overwrite races; BrokenPipe before/after one LF; two-file commit ordering; every exit precedence branch.
- Packaging: editable and clean wheel resolve identical raw resource bytes and output.
- Output: slow sink, queue full, disk full, permission, broken pipe, stderr failure, temp collision, fsync and replace injection.
- Performance: frozen saturated benchmark plus 10-minute manifested interactive measurements.
- AC-12/13 subjective and empirical protocols remain independent post-Build Evidence, never self-certified.

## Security, privacy, accessibility, and IP

No network, subprocess download, dynamic code, eval, pickle, shell interpretation, personal-data persistence, locale/timezone dependency, filesystem enumeration, or current-directory resource lookup. External paths are size-bounded and schema-validated before model construction. UI, contrast, glyph, flash, keyboard, silhouette, original-expression, font, and empty-audio obligations remain exactly PRD-001. Pygame is initialized only in interactive mode.

## Delivery, migration, rollback, and observability

This is a versioned local source/wheel release with no user data or service migration. CandidateIdentity plus trace and raw gameplay digest bind every Prove run. Any member change invalidates affected evidence. Rollback withdraws the tuple, restores the last passing tag plus resource/lock/manifests, verifies digests, and reruns frozen unit/golden and affected manifested checks.

CanonicalSnapshot/events are gameplay observability. DiagnosticProjection separately carries clocks, FPS, counts/peaks, backpressure, errors, manifests and stream digest. F3 changes only DiagnosticProjection. Neither diagnostic enablement nor sink success changes model transitions; a required sink failure terminates according to exit ownership.

## Risks and mitigations

- Large orchestrator: retain one visible owner and extract only pure helpers.
- Protocol rigidity: version schemas deliberately; never silently accept or rewrite.
- Pygame timing variance: isolate it, use exact integer mapping, preserve normalized trace, and bind empirical claims to manifests.
- Pure object allocation: allow private builders and immutable structural sharing only.
- Packaging drift: importlib.resources plus editable/wheel byte comparison.
- Performance/backpressure: fixed budgets, saturated benchmark, bounded queue, synchronous stop-on-failure.
- Oracle self-confirmation: independent pre-Green constants/digests are mandatory.

## Completion Criteria

- Exactly 15 production modules obey L3; stdlib diagnostics is legal in CLI/headless, and headless gameplay plus summary runs with Pygame absent.
- initial_state/advance is the only lifecycle/tick seam; exact initial/exit projections, state-aware live addressing, headless completion, and every call-table/vector pass.
- Config, trace, event, snapshot, directions, fixtures, candidate identity, packaging, resource and license contracts are exact and digest-bound.
- CanonicalSnapshot is diagnostic-free and exact; exhaustive DiagnosticProjection/summary covers every active-PRD field with ordered-stream linkage, and mutations cannot change gameplay bytes.
- Independent pre-Green PCG/Q/direction/schema/trace/event/replay constants and digests exist and coder tests consume them unchanged.
- Clock boundary, clamp, tie, late, catch-up, START/GAME_OVER dwell and transition-stall rebase vectors pass; live-normalized trace equals headless.
- CLI grammar/default/resource/path tests and output, backpressure, disk-full, both broken-pipe branches, stderr ownership, exit precedence, atomic cleanup/ordering, benchmark, and source/wheel tests pass.
- PRD AC-01..13 and independent Prove obligations remain satisfied before release.

## Affected Files and Module Count

- Exactly 15 production Python modules listed above.
- Canonical resource families: config, directions, trace/event/snapshot schemas, control/exit/live/CLI fixtures and fixture manifest, asset/license manifest, release manifest, packaging/lock metadata, documentation, and mirrored tests. No production module is added: lifecycle changes remain in model/simulation, trace/session execution in input_trace/headless, state-aware polling in input_pygame/app, and grammar/sink/error ownership in cli/events/diagnostics.
- C4 applies: L1 context, corrected L2 one executable plus local artifact store, and L3 validation/error/output/component flows are included.

## Unresolved Assumptions

- Real OS/Pygame delivery fidelity, M1-M3 performance, font fallback, accessibility, learnability, silhouette identification, balance, and original-expression judgment remain empirical Prove questions.
- There are no unresolved coder-choice semantics for lifecycle, schemas, snapshots, committed difficulty, immutability, diagnostics/linkage, dependency boundary, session clock rebase, direction derivation/tolerance, packaging, output, or performance.
- Optional sound remains absent with sound_assets exactly empty.

## Appendix A — Normative schemafreeze-v1 generator

The following source is exact UTF-8/LF. Execute with CPython 3.12.10. Its TSV output exposes name, byte length, digest, and base64 only for oracle transport; the decoded bytes are the canonical JSON documents defined above.

```python
import base64, hashlib, json

U64={"type":"integer","minimum":0,"maximum":18446744073709551615}
I64={"type":"integer","minimum":-9223372036854775808,"maximum":9223372036854775807}
NN={"type":"integer","minimum":0,"maximum":9223372036854775807}
VEC={"type":"array","prefixItems":[I64,I64],"items":False,"minItems":2,"maxItems":2}
def obj(props, req=None):
    return {"type":"object","additionalProperties":False,"properties":props,"required":req or list(props)}
def enum(*xs): return {"enum":list(xs)}
def nullable(s): return {"anyOf":[s,{"type":"null"}]}
def exact(v):
    if isinstance(v,dict): return obj({k:exact(x) for k,x in v.items()})
    if isinstance(v,list): return {"type":"array","prefixItems":[exact(x) for x in v],"items":False,"minItems":len(v),"maxItems":len(v)}
    return {"const":v}

default={
"cannon":{"pivot_x_q":26214400,"pivot_y_q":36175872,"angle_default_deg":-90,"angle_min_deg":-165,"angle_max_deg":-15,"rotation_deg_per_tick":1,"barrel_length_q":2490368,"projectile_origin_q":2752512,"next_fire_initial_tick":0},
"difficulty":{"ticks_per_level":7200,"max_level":5},
"entity_caps":{"global":200,"projectile":60,"helicopter":12,"parachutist":80,"bomber":4,"bomb":24},
"geometry":{"ground_y_q":36175872,"centerline_x_q":26214400,"cannon_half_w_q":1835008,"cannon_half_h_q":786432,"cannon_offset_y_q":786432,"projectile_radius_q":196608,"helicopter_half_w_q":2097152,"helicopter_half_h_q":786432,"body_half_w_q":393216,"body_half_h_q":786432,"canopy_half_w_q":983040,"canopy_half_h_q":393216,"canopy_offset_y_q":-1572864,"bomber_half_w_q":2359296,"bomber_half_h_q":917504,"bomb_radius_q":393216},
"projectile":{"speed_q_per_tick":283989,"cooldown_ticks":22,"lifetime_ticks":240},
"rng":{"base_seed":1981,"algorithm":"pcg-xsh-rr-64-32-fixed-v1"},
"schema_version":1,
"spawn":{"initial_helicopter_tick":120,"initial_bomber_tick":1440,"denied_aircraft_retry_ticks":60,"helicopter_interval_ticks":[[384,480],[348,444],[312,408],[276,372],[240,336],[204,300]],"bomber_interval_ticks":[[2880,3600],[2520,3240],[2160,2880],[1800,2520],[1440,2160],[1200,1920]],"helicopter_speed_q_per_tick":[49152,53521,57890,62259,66628,70997],"bomber_speed_q_per_tick":[68267,73728,79189,84651,90112,95573],"helicopter_lanes_y_q":[4587520,6553600,8519680],"helicopter_drop_x_px":[160,640],"helicopter_drop_numerator":[11,12,13,14,15,16],"helicopter_drop_denominator":20,"helicopter_spawn_x_ltr_q":-2097153,"helicopter_spawn_x_rtl_q":54525952,"bomber_spawn_x_ltr_q":-2359297,"bomber_spawn_x_rtl_q":54788096,"bomber_y_q":2621440,"bomber_corridor_x_q":[20316160,32112640],"body_free_fall_q_per_tick":65536,"canopy_descent_q_per_tick":30037,"uncontrolled_fall_q_per_tick":120149,"canopy_open_y_q":12451840,"bomb_accel_q_per_tick2":1001},
"terminal":{"side_threshold":6},
"timing":{"tick_hz":120,"render_fps_cap":60,"frame_clamp_ns":250000000},
"viewport":{"width_px":800,"height_px":600,"resizable":False}}
config=exact(default); config["$schema"]="https://json-schema.org/draft/2020-12/schema"; config["$id"]="urn:operation-skyshield:schema:config-v1"; config["properties"]["rng"]["properties"]["base_seed"]=U64

header=obj({"v":{"const":1},"type":{"const":"trace_header"},"trace_id":{"type":"string","pattern":"^[a-z0-9][a-z0-9._-]{0,63}$"},"session_count":{"type":"integer","minimum":0,"maximum":10000}})
command=obj({"v":{"const":1},"type":{"const":"command"},"session_index":NN,"tick":{"type":"integer","minimum":-1,"maximum":9223372036854775807},"ordinal":NN,"kind":enum("LEFT_DOWN","LEFT_UP","RIGHT_DOWN","RIGHT_UP","FIRE_DOWN","FIRE_UP","ENTER_DOWN","ESC_DOWN","CLOSE")})
trace={"$schema":"https://json-schema.org/draft/2020-12/schema","$id":"urn:operation-skyshield:schema:trace-v1","title":"One canonical trace-v1 JSONL record; stream constraints are RFC-002","oneOf":[header,command]}

input_state=obj({"fire":{"type":"boolean"},"left":{"type":"boolean"},"right":{"type":"boolean"}})
denials=obj({"bomb_subtype_denied":NN,"bomber_subtype_denied":NN,"global_cap_denied":NN,"helicopter_subtype_denied":NN,"parachutist_subtype_denied":NN,"projectile_subtype_denied":NN})
deadlines=obj({"bomber_tick":NN,"helicopter_tick":NN})
release=obj({"attempt_tick":nullable(NN),"child_kind":nullable(enum("PARACHUTIST","BOMB")),"outcome":nullable(enum("ADMITTED","GLOBAL_CAP","SUBTYPE_CAP")),"status":enum("NONE","ARMED","TRIGGERED","SPENT"),"trigger_x_q":nullable(I64),"trigger_y_q":nullable(I64)})
common={"age_ticks":NN,"kind":None,"pos":VEC,"seq":NN,"vel":VEC}
def ent(kind, extra={}):
    p=dict(common); p["kind"]={"const":kind}; p.update(extra); return obj(p)
entities={"oneOf":[ent("PROJECTILE"),ent("HELICOPTER",{"direction":enum("LEFT_TO_RIGHT","RIGHT_TO_LEFT"),"lane_y_q":I64,"release_status":release}),ent("PARACHUTIST",{"body_state":enum("FREE_FALL","CANOPY_DESCENT","UNCONTROLLED_FALL")}),ent("BOMBER",{"direction":enum("LEFT_TO_RIGHT","RIGHT_TO_LEFT"),"release_status":release}),ent("BOMB")]}
pending=obj({"attempt_tick":NN,"child_kind":enum("PARACHUTIST","BOMB"),"parent_seq":NN,"trigger_x_q":I64,"trigger_y_q":I64})
snapshot_props={"app_state":enum("START","PLAYING","GAME_OVER","EXIT"),"cannon_angle_deg":{"type":"integer","minimum":-165,"maximum":-15},"denial_counters":denials,"difficulty":{"type":"integer","minimum":0,"maximum":5},"entities":{"type":"array","items":entities},"input_state":input_state,"left_count":NN,"next_entity_seq":NN,"next_fire_tick":NN,"pending_releases":{"type":"array","items":pending},"right_count":NN,"rng_state":U64,"score":{"type":"integer"},"session_index":NN,"spawn_deadlines":deadlines,"terminal_cause":nullable(enum("BOMB","LEFT_OVERRUN","RIGHT_OVERRUN")),"tick":{"type":"integer","minimum":-1,"maximum":9223372036854775807}}
snapshot=obj(snapshot_props); snapshot["$schema"]="https://json-schema.org/draft/2020-12/schema"; snapshot["$id"]="urn:operation-skyshield:schema:snapshot-v1"

def payload(props):
    p=dict(props); p["session_index"]=NN; return obj(p)
branches=[]
def ev(t, phases, p, es="nullable", ts="nullable"):
    props={"v":{"const":1},"tick":{"type":"integer","minimum":-1,"maximum":9223372036854775807},"phase":{"enum":phases},"ordinal":NN,"type":{"const":t},"entity_seq":NN if es=="int" else {"type":"null"},"target_seq":NN if ts=="int" else {"type":"null"},"payload":p}; branches.append(obj(props))
ev("state_transition",[0,9],payload({"cause":nullable(enum("BOMB","LEFT_OVERRUN","RIGHT_OVERRUN")),"from":enum("START","PLAYING","GAME_OVER","EXIT"),"to":enum("START","PLAYING","GAME_OVER","EXIT")}))
ev("input_changed",[1],payload({"key":enum("LEFT","RIGHT","FIRE"),"pressed":{"type":"boolean"}}))
ev("projectile_spawned",[1],payload({"pos":VEC,"vel":VEC}),"int")
ev("difficulty_changed",[2],payload({"from":{"type":"integer","minimum":0,"maximum":5},"to":{"type":"integer","minimum":0,"maximum":5}}))
ev("aircraft_spawned",[3],payload({"direction":enum("LEFT_TO_RIGHT","RIGHT_TO_LEFT"),"kind":enum("HELICOPTER","BOMBER"),"pos":VEC,"vel":VEC}),"int")
ev("spawn_denied",[1,3],payload({"kind":enum("PROJECTILE","HELICOPTER","BOMBER"),"reason":enum("GLOBAL_CAP","SUBTYPE_CAP"),"retry_tick":nullable(NN)}))
ev("child_spawned",[3],payload({"kind":enum("PARACHUTIST","BOMB"),"pos":VEC,"vel":VEC}),"int","int")
ev("child_release_denied",[3],payload({"attempt_tick":NN,"child_type":enum("parachutist","bomb"),"parent_seq":NN,"reason":enum("global_cap","subtype_cap")}))
ev("release_triggered",[4],payload({"attempt_tick":NN,"child_type":enum("PARACHUTIST","BOMB"),"trigger_pos":VEC}),"int")
ev("body_state_changed",[4],payload({"from":enum("FREE_FALL","CANOPY_DESCENT","UNCONTROLLED_FALL"),"reason":{"const":"CANOPY_OPEN"},"to":enum("FREE_FALL","CANOPY_DESCENT","UNCONTROLLED_FALL")}),"int")
ev("body_state_changed",[5],payload({"from":enum("FREE_FALL","CANOPY_DESCENT","UNCONTROLLED_FALL"),"reason":{"const":"CANOPY_HIT"},"to":enum("FREE_FALL","CANOPY_DESCENT","UNCONTROLLED_FALL")}),"int","int")
ev("hit_resolved",[5],payload({"score_delta":{"type":"integer"},"target_component":enum("BOMB","CANOPY","BODY","HELICOPTER","BOMBER")}),"int","int")
ev("score_changed",[5],payload({"delta":{"type":"integer"},"from":{"type":"integer"},"to":{"type":"integer"}}))
ev("cannon_hit",[6],payload({}),"int")
ev("landing",[7],payload({"from_count":NN,"side":enum("LEFT","RIGHT"),"to_count":NN}),"int")
ev("ground_impact",[7],payload({"kind":enum("PARACHUTIST","BOMB"),"state":nullable(enum("FREE_FALL","CANOPY_DESCENT","UNCONTROLLED_FALL"))}),"int")
ev("entity_culled",[8],payload({"kind":enum("PROJECTILE","HELICOPTER","PARACHUTIST","BOMBER","BOMB"),"reason":enum("BOUNDS","LIFETIME")}),"int")
ev("terminal_selected",[9],payload({"cause":enum("BOMB","LEFT_OVERRUN","RIGHT_OVERRUN"),"left_count":NN,"right_count":NN}))
ev("snapshot",[0,10],snapshot)
events={"$schema":"https://json-schema.org/draft/2020-12/schema","$id":"urn:operation-skyshield:schema:events-v1","title":"One canonical events-v1 JSONL record","oneOf":branches}

manifest_row=obj({"derivation_method":enum("exact-rational","hand-derived-state","normative-rfc-bytes","schemafreeze-v1","trace-construction","fault-injection"),"independent_reviewer":{"type":"string","pattern":"^[a-z0-9][a-z0-9._/-]{0,127}$"},"path":{"type":"string","pattern":"^fixtures/[a-z0-9][a-z0-9._/-]{0,191}$"},"reviewed_at":{"type":"string","pattern":"^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$"},"sha256":{"type":"string","pattern":"^[0-9a-f]{64}$"}})
manifest=obj({"fixtures":{"type":"array","items":manifest_row,"minItems":1},"schema_version":{"const":1}}); manifest["$schema"]="https://json-schema.org/draft/2020-12/schema"; manifest["$id"]="urn:operation-skyshield:schema:fixture-manifest-v1"

docs={"config-v1.json":config,"events-v1.json":events,"fixture-manifest-v1.json":manifest,"snapshot-v1.json":snapshot,"trace-v1.json":trace}
for name, doc in docs.items():
    raw=(json.dumps(doc,ensure_ascii=False,separators=(",",":"),sort_keys=True)+"\n").encode()
    print(name,len(raw),hashlib.sha256(raw).hexdigest(),base64.b64encode(raw).decode(),sep="\t")
```
























