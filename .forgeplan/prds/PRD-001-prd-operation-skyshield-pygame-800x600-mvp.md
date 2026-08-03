---
depth: standard
id: PRD-001
kind: prd
last_modified_at: 2026-08-01T21:26:08.249282+00:00
last_modified_by: codex-mcp-client/0.146.0-alpha.9.2
links:
- target: NOTE-001
  relation: based_on
status: active
title: 'PRD: Operation Skyshield — Pygame 800x600 MVP'
---

# PRD-001: Operation Skyshield — Python/Pygame 800x600 MVP

## Document Control and Traceability

- Parent product Brief: NOTE-001, status active.
- Required relationship: PRD-001 based_on NOTE-001.
- Methodology: BMAD product requirements, Standard depth.
- Working and release name: Operation Skyshield. The product must not use Sabotage in its executable title, UI, package name, or marketing.
- This PRD resolves the implementation obligations in NOTE-001 without authorizing implementation. It remains draft until independently reviewed and guarded activation succeeds.

## Executive Summary

### Vision

Deliver a compact, single-player desktop arcade session in a fixed 800x600 window where a stationary cannon defends against helicopters, parachutists, bombers, and bombs through readable keyboard-only play, deterministic rules, and immediate restart.

### Problem

Players seeking a short retro arcade experience need a game whose objective, threats, controls, scoring, feedback, and failure conditions can be understood within one minute. Existing historical references do not provide a legally safe, implementation-ready specification for a new desktop MVP, and ambiguity in canopy destruction, landing sides, timing, and collisions would create inconsistent play. The product must therefore preserve the recognizable air-defense loop described by NOTE-001 while using original visuals, naming, balance, code, deterministic rules, and measurable acceptance criteria.

### Target Users

| Persona | Description | Need |
|---|---|---|
| Casual desktop arcade player | Wants a 2–10 minute local session | Immediate controls, readable threats, visible score, fast restart |
| Maintainer or tester | Reproduces rules and failures across machines | Seeded randomness, fixed-step timing, diagnostics, explicit collision rules |

### Differentiators

- A mechanically recognizable air-defense loop expressed with original geometric presentation.
- Fully specified deterministic simulation and collision outcomes suitable for automated verification.
- No network, account, external asset, audio, or packaging dependency in the core loop.

## Product Hypotheses

- H1 — Learnability: if the start screen shows Left/Right, Space, Enter, and Esc and every threat has a distinct shape and motion, a first-time player can state the goal and both loss conditions within 60 seconds and intentionally hit a target within 30 seconds.
- H2 — Tension curve: if spawn intervals tighten once per elapsed minute through level 5 while all caps remain bounded, helicopter/parachutist pressure and bomber pressure are both higher at L5 than L1, and every qualifying 10-minute seeded PLAYING run has no threat-free interval longer than 8 seconds under the exact interval semantics in Spawn Cadence and Difficulty Curve.
- H3 — Fair destroyed-canopy rule: if shooting a deployed canopy visibly produces an uncontrolled fall that cannot join a landing-side count, players can predict its outcome after observing it once; automated scenarios produce the same score and side counts for identical seed and input trace.
- H4 — Technical stability: if simulation uses a fixed step, stale entities are culled, and active dynamic entities never exceed 200, a 10-minute diagnostic run averages at least 58 rendered FPS under the supported matrix without simulation divergence or an uncaught error.

## Goals and Success Criteria

| ID | Criterion | Target | Measurement |
|---|---|---|---|
| SC-01 | Complete playable loop | Start, aim, fire, score, lose by either loss class, restart, and exit all work in one application run | Automated state tests plus manual smoke test before MVP acceptance |
| SC-02 | Learnability | At least 4 of 5 eligible first-time participants independently explain the goal and both loss conditions within 60 seconds of the first rendered START frame and intentionally destroy a named target within 30 seconds of the first rendered PLAYING frame | Mandatory independent post-implementation Prove evidence from the repeatable five-person protocol, bound to the exact candidate identity, before MVP acceptance/release |
| SC-03 | Difficulty growth | At minute 5, difficulty level is 5 and at least helicopter and bomber mean spawn intervals are lower than at minute 1 | Seeded telemetry assertions |
| SC-04 | Stability | 10-minute run averages at least 58 FPS, has no uncaught exception, and peak dynamic entities is at most 200 | Diagnostic run on each supported OS baseline |
| SC-05 | Determinism | Same revision, canonical configuration bytes, lookup-table bytes, seed, and tick-indexed input trace produce byte-identical canonical gameplay JSONL and terminal snapshot | Three replays on each exact manifest-tested M1–M3 acceptance baseline |
| SC-06 | Immediate replay | Enter from Game Over starts a clean session within 500 ms without process restart | Instrumented state-transition test |
| SC-07 | Candidate balance proof | The exact implemented candidate passes the independent 100-seed simulation and five-person learnability protocol without silent tuning | Mandatory post-implementation Prove gate bound to exact build, configuration, direction-lookup-table, and event-schema SHA-256 digests before MVP acceptance/release |

## Product Scope

### MVP In Scope

- One local keyboard-only game mode in a fixed, non-resizable 800x600 window.
- Start, Playing, Game Over, and Exit states.
- Cannon, player projectiles, helicopters, parachutists, canopies, bombers, and bombs.
- Complete collision, score, landing-side, and loss rules in this PRD.
- Time-based difficulty levels 0 through 5.
- Configurable numeric balance, deterministic RNG seed, fixed-step simulation, diagnostics, cleanup, and hard entity cap.
- Original geometric graphics and text HUD; optional original sound effects may be omitted.

### Out of Scope

- Historical or pixel-exact recreation; original game name, branding, code, sprites, sounds, layouts, or balance.
- Parachutist walking, human pyramids, melee attacks, or cannon damage from falling bodies.
- Mouse, gamepad, touch, browser, mobile, fullscreen, scaling, remapping, pause, settings menus, save data, profiles, achievements, leaderboards, network play, multiplayer, installers, or standalone executable packaging.
- Music and any gameplay requirement that depends on hearing.
- Multiple maps, level editor, narrative, bosses, power-ups, ammunition economy, or persistent progression.

### Growth Vision

Possible later work may add remapping, sound, packaging, gamepad input, additional enemy patterns, and local high scores, but none may alter MVP acceptance.

## User Journeys

### Journey 1: First Session

| Step | Player action | Product response |
|---|---|---|
| 1 | Launches the documented command | Opens an 800x600 Start screen with title, controls, objective, and loss conditions |
| 2 | Presses Enter | Resets session data and enters Playing |
| 3 | Holds Left or Right and presses Space | Rotates the barrel within limits and emits rate-limited projectiles |
| 4 | Hits threats and observes landings | Applies the exact outcome matrix, updates score and side counters, and shows feedback |
| 5 | Meets a loss condition | Freezes gameplay and enters Game Over with final score, cause, restart, and exit prompts |
| 6 | Presses Enter or Esc | Starts a clean next session or exits cleanly |

### Journey 2: Deterministic Verification

| Step | Tester action | Product response |
|---|---|---|
| 1 | Sets balance constants, base seed, and diagnostic mode | Displays or records effective configuration, seed, build/runtime, and simulation values |
| 2 | Supplies a timestamped input trace | Advances on fixed ticks and logs ordered spawns, collisions, scores, counters, cap denials, and state transitions |
| 3 | Repeats on the supported matrix | Produces the same gameplay event sequence and terminal result |
| 4 | Runs for 10 minutes | Reports average FPS, peak entities, difficulty changes, and errors |

## Game States and Transitions

| Current state | Event | Next state | Required effects |
|---|---|---|---|
| START | Enter key-down | PLAYING | Create session index 0 on first start, reset score/counters/entities/timers, derive seed, begin tick 0 |
| START | Esc or window close | EXIT | Cleanly stop loop and return exit code 0 |
| PLAYING | Bomb overlaps cannon hitbox | GAME_OVER | Record cause BOMB, freeze simulation after resolving the current tick, retain final HUD values |
| PLAYING | Left landed count reaches threshold | GAME_OVER | Record cause LEFT_OVERRUN on the incrementing tick |
| PLAYING | Right landed count reaches threshold | GAME_OVER | Record cause RIGHT_OVERRUN on the incrementing tick |
| PLAYING | Esc or window close | EXIT | Cleanly stop immediately; no confirmation |
| GAME_OVER | Enter key-down | PLAYING | Increment session index, clear all entities and input state, reset score/counters/timers, derive next session seed, start tick 0 within 500 ms |
| GAME_OVER | Esc or window close | EXIT | Cleanly stop and return exit code 0 |
| Any non-EXIT | Uncaught internal error | EXIT | Attempt one diagnostic error record and return non-zero; no silent continuation |

Enter auto-repeat must not trigger multiple starts. Simultaneous terminal events in one tick resolve all collision and landing score effects first, then choose cause priority BOMB, LEFT_OVERRUN, RIGHT_OVERRUN. Only the selected cause is shown.

## Keyboard Controls

| Key | START | PLAYING | GAME_OVER |
|---|---|---|---|
| Enter | Start | No action | Restart |
| Left | No action | Rotate counter-clockwise while held | No action |
| Right | No action | Rotate clockwise while held | No action |
| Space | No action | Fire on key-down or while held subject to cooldown | No action |
| F3 | Toggle diagnostic overlay | Toggle diagnostic overlay | Toggle diagnostic overlay |
| Esc | Exit | Exit | Exit |
| Window close | Exit | Exit | Exit |

If Left and Right are held together, angular velocity is zero. The cannon barrel pivot is fixed at (400,552), default angle is -90 integer degrees, rotation is exactly 1 degree per simulation tick (120 degrees/second), and the inclusive clamp is -165 through -15 degrees. Barrel length is exactly 38 pixels from pivot to tip. A projectile center is created 42 pixels from the pivot along the canonical direction vector (the 38-pixel barrel plus projectile radius 3 plus a 1-pixel clearance), then moves at 520 pixels/second. Fire cooldown is canonically 22 ticks = 11/60 second: a shot on tick t makes the next shot eligible at tick t+22; no decimal-second approximation or tolerance may shorten this interval. A denied shot produces no score change.

## Coordinate, Numeric, and Entity Rules

- Origin is top-left. X increases right and Y increases downward. Gameplay ground line is y=552. The landing-side centerline is x=400. Entity `position` means hitbox center unless an offset is stated.
- Gameplay position, velocity, acceleration, radius, and hitbox extents are signed fixed-point integers with scale 65,536 units per pixel (Q16 fractional precision carried in Python integers); gameplay collision code may not use binary floating point. Decimal configuration literals convert once with round-half-away-from-zero. Per-second velocity converts to per-tick Q units as `round_half_away(value * 65536 / 120)`; acceleration converts as `round_half_away(value * 65536 / 14400)`. Each movement phase adds integer velocity to integer position, then integer acceleration to velocity. Angles are integer degrees.
- Direction components for the inclusive integer angles -165 through -15 come from one checked-in canonical Q1.30 lookup table. Projectile Q velocity and its 42-pixel origin offset are computed with integer multiply followed by round-half-away-from-zero. The table bytes and SHA-256 are configuration inputs, appear in the acceptance manifest, and must be identical on M1–M3. No runtime trigonometric function affects gameplay.
- Default collision geometry is normative:

| Entity/component | Shape | Dimensions | Offset from entity position |
|---|---|---:|---:|
| Cannon | Axis-aligned rectangle | 56 x 24 pixels | center (0,+12) from barrel pivot (400,552), bounds x=372..428 and y=552..576 |
| Player projectile | Circle | radius 3 pixels | center at projectile position |
| Helicopter | Axis-aligned rectangle | 64 x 24 pixels | center (0,0) |
| Parachutist body | Axis-aligned rectangle | 12 x 24 pixels | center (0,0) |
| Canopy | Axis-aligned rectangle | 30 x 12 pixels | center (0,-24) from its body center |
| Bomber | Axis-aligned rectangle | 72 x 28 pixels | center (0,0) |
| Bomb | Circle | radius 6 pixels | center (0,0) |

- Rectangle min/max edges and circle circumferences are inclusive. Rectangle/rectangle contact exists when both inclusive axis projections overlap. Circle/circle contact exists when squared center distance is less than or equal to squared summed radii. Circle/rectangle contact clamps the circle center to the inclusive rectangle bounds and compares squared Q-unit distance less than or equal to squared radius. There is no collision epsilon and visual decoration never expands a hitbox.
- Cannon: stationary and destroyed only by a live bomb contact. Falling bodies, helicopters, bombers, canopies, and player projectiles cannot damage it.
- Player projectile: radius 3, removed on first valid hit, when its full circle has no point in the half-open viewport [0,800) x [0,600), or at age 240 ticks. Default projectile cap is 60.
- Helicopter: its normative half-width is 32 pixels = 2,097,152 Q units. For left-to-right travel its center spawns at x=-2,097,153 Q, so its inclusive max_x is -1 Q; for right-to-left travel its center spawns at x=54,525,952 Q = (800+32)*65,536, so its inclusive min_x is 52,428,800 Q = 800*65,536. These are the exact source-side culling-boundary coordinates, not configurable offsets. Its y lane is selected from 70, 100, or 130 by the PRNG mapping below; speed is 90 + 8L pixels/second. It is culled when its full rectangle has no point in the viewport. Each has exactly one sampled drop decision: a failed Bernoulli gives it no child-release opportunity; a successful Bernoulli gives it exactly one parachutist-release opportunity at its sampled drop x. Triggering that opportunity stores the helicopter center and aircraft creation sequence in a pending release record for exactly one creation attempt in phase 3 of the next tick.
- Parachutist: its body center begins in FREE_FALL at 120 pixels/second. When the movement phase first makes body center y >=190, it changes to CANOPY_DESCENT and obtains the separately hittable canopy before collision phases, unless removed. CANOPY_DESCENT speed is 55 pixels/second. A destroyed canopy changes the surviving body to UNCONTROLLED_FALL at 220 pixels/second.
- Canopy: exists only while its owner is in CANOPY_DESCENT with the geometry above; it is removed with its owner and does not count independently toward the global cap.
- Bomber: its normative half-width is 36 pixels = 2,359,296 Q units. For left-to-right travel its center spawns at x=-2,359,297 Q, so its inclusive max_x is -1 Q; for right-to-left travel its center spawns at x=54,788,096 Q = (800+36)*65,536, so its inclusive min_x is 52,428,800 Q = 800*65,536. These are the exact source-side culling-boundary coordinates, not configurable offsets. Its y is exactly 40 pixels, speed is 125 + 10L pixels/second, and it has exactly one bomb-release opportunity when its horizontal center first lies in the inclusive drop corridor x=[310,490]. If one movement step crosses the whole corridor, segment/corridor intersection counts as entry. Triggering stores the bomber center and aircraft creation sequence in a pending release record for exactly one creation attempt in phase 3 of the next tick. An admitted attempt creates exactly one bomb; a cap-denied attempt creates none, so “one release” means one opportunity and attempt, not a guarantee that a bomb entity exists.
- Bomb: center begins at its bomber center, inherits its bomber's horizontal velocity, has vertical velocity 0, and then accelerates downward at 220 pixels/second squared. It is removed on projectile hit, cannon hit, or ground/bounds cleanup.
- A body ground crossing occurs exactly when previous body bottom <552 and current body bottom >=552. A bomb ground crossing occurs exactly when previous bomb bottom <552 and current bomb bottom >=552. Viewport culling occurs when max_x<0, min_x>=800, max_y<0, or min_y>=600 in Q units; ground crossing takes precedence over generic bottom culling.
- All spawnable entities and the cannon must be visually distinguishable by silhouette, position, and motion without reliance on hue or sound.

## Landing, Centerline, and Counts

A parachutist reaches a landing decision on the first tick satisfying previous body bottom <552 and current body bottom >=552 after movement. Exact edge contact at y=552 is a crossing. Projectile collision is earlier in the tick, so a body removed by a projectile cannot land; a canopy destroyed on that tick makes the body UNCONTROLLED_FALL before the ground decision.

- CANOPY_DESCENT at the crossing survives, changes atomically to LANDED, increments exactly one side counter on that same tick, emits one landing event, and is then removed from active dynamic entities.
- FREE_FALL cannot normally reach the line because the canopy opens at y=190; if configuration prevents opening, its crossing follows UNCONTROLLED_FALL.
- UNCONTROLLED_FALL at the crossing dies on impact, is removed, awards zero additional points, and increments neither side.
- A surviving body with center x < 400 increments Left. Center x >= 400 increments Right, so x=400 deterministically belongs to Right.
- Default independent loss threshold is 6 on either side. Increment from 5 to 6 causes Game Over on that same tick. The other side is not combined with it.
- LANDED is an event/terminal entity state, not a walking actor; no landed body persists on the field.

## Collision, Outcome, and Scoring Matrix

Collision processing within a tick is deterministic: sort player projectiles by creation sequence, then test candidate targets by priority Bomb, Canopy, Parachutist body, Helicopter, Bomber and then by target creation sequence. Each projectile resolves at most one target. A target removed by an earlier projectile cannot be hit again.

| Collision or event | Target state | Outcome | Score delta | Side count | Terminal effect |
|---|---|---|---:|---|---|
| Projectile hits helicopter | Any live | Remove helicopter; any already released parachutist remains | +100 | None | None |
| Projectile hits bomber | Any live | Remove bomber; any already released bomb remains | +250 | None | None |
| Projectile hits bomb | Live | Remove bomb | +50 | None | Prevents that bomb loss |
| Projectile hits parachutist body | FREE_FALL | Remove body | +25 | None | None |
| Projectile hits parachutist body | CANOPY_DESCENT | Remove body and canopy | +25 | None | None |
| Projectile hits parachutist body | UNCONTROLLED_FALL | Remove body | +25 | None | None |
| Projectile hits canopy | CANOPY_DESCENT | Remove canopy, change owner to UNCONTROLLED_FALL | +10 | None | None |
| Projectile overlaps canopy and body | CANOPY_DESCENT | Target priority selects canopy only; projectile consumed; body begins uncontrolled fall | +10 | None | None |
| Projectile hits absent canopy | Other body state | No collision candidate; projectile continues | 0 | None | None |
| CANOPY_DESCENT crosses ground | Live body | Emit landing and remove | 0 | Left or Right +1 | Loss if resulting side count is 6 |
| UNCONTROLLED_FALL crosses ground | Live body | Remove as fatal impact | 0 | None | None |
| Bomb overlaps cannon | Live bomb | Remove bomb and destroy cannon | 0 | None | Game Over cause BOMB |
| Bomb crosses ground away from cannon | Live bomb | Remove bomb | 0 | None | None |
| Falling body overlaps cannon or another entity | Any | No gameplay collision | 0 | None | None |
| Hostile entity overlaps another hostile entity | Any | No gameplay collision | 0 | None | None |
| Projectile crosses bounds or lifetime | Live | Remove projectile | 0 | None | None |
| Aircraft crosses bounds | Live | Remove aircraft; released child persists | 0 | None | None |

Score begins at 0, never decreases, is a non-negative integer, and changes only through the five positive hit rows above. Multiple valid effects in one tick are applied in deterministic projectile order before terminal state selection.

## Total Ordered Tick Pipeline

Every PLAYING tick executes the following phases exactly once in this total order:

1. **Input:** assign captured events to this tick, update held-key state, rotate/clamp the cannon, and create an eligible shot. A projectile created here is visible to phases 4–10 of the same tick.
2. **Difficulty and timers:** derive L from the tick index, advance entity ages/cooldowns, and mark due spawn/release deadlines. A boundary change is visible to spawn interval sampling in phase 3.
3. **Spawn and release:** process due helicopter then bomber spawns, each by deadline then creation sequence; then process pending parachutist and bomb release attempts by parent aircraft creation sequence. Successful creations receive monotonically increasing creation sequence IDs and are visible from phase 4. A denied scheduled helicopter or bomber spawn emits its cap event and receives the specified 60-tick retry. A denied child release follows the one-shot denial rule below: its opportunity is permanently consumed and no retry is scheduled.
4. **Movement and state transitions:** move all live dynamic entities by creation sequence, apply bomb acceleration after its position update, detect a successful helicopter decision crossing its sampled x or a bomber entering/crossing its corridor, atomically mark that aircraft release opportunity triggered/spent, and store the pending release for the next tick; then perform canopy-opening transitions. Newly created phase-3 entities move on their creation tick. Previous and current bounds are retained for crossing tests. A pending release record is immutable, is not a dynamic entity, consumes no cap slot, and survives later projectile removal or phase-8 culling of its parent so every trigger produces exactly one next-tick attempt at the stored trigger center.
5. **Projectile collisions:** use projectile creation sequence and target priority/order from the matrix. Removal is immediate: a consumed projectile or removed target is invisible to every later candidate and phase. Collision score deltas are queued in event order. A projectile-hit bomb therefore cannot hit the cannon later that tick.
6. **Bomb-to-cannon contacts:** test remaining live bombs by creation sequence against the inclusive cannon rectangle. Contact removes the bomb immediately and queues BOMB. A live bomb contacting cannon on the same tick as ground contact causes BOMB because this phase is earlier.
7. **Ground crossings:** process remaining bodies then bombs by creation sequence. A canopy destroyed in phase 5 is already absent, so its body impacts without a landing count. A body removed in phase 5 is invisible. Queue landing count changes and remove crossing entities immediately; bombs crossing away from cannon are removed.
8. **Commit scoring, counts, removals, and culling:** apply queued score/count deltas in their established event order, finalize all pending removals, then lifetime/bounds-cull survivors by entity type and creation sequence. Culling never cancels an earlier collision or crossing event.
9. **Terminal resolution:** after all score/count effects, choose BOMB, then LEFT_OVERRUN, then RIGHT_OVERRUN. If selected, transition to GAME_OVER and freeze before the next tick; effects already committed remain.
10. **Canonical log snapshot:** serialize ordered events and one post-tick snapshot. Events are ordered by phase number, then within-phase resolution order, then creation sequence. Removed entities never appear in the live-entity snapshot.

An entity is live in a phase only if created by an earlier visible phase and not immediately removed. State changes are visible to all later phases in the same tick. No later phase can resurrect, collide with, score from, or count an entity removed earlier. The sole release exception is an immutable pending release record already created by a live aircraft trigger in phase 4: it performs its one phase-3 attempt on the next tick even if the parent was removed or culled after triggering; removal before the trigger produces no pending record, attempt, denial event, or counter change.

## Spawn Cadence and Difficulty Curve

Difficulty level L is min(5, floor(tick_index / 7200)). It changes exactly at tick indices 7200, 14400, 21600, 28800, and 36000 and never decreases within a session.

| Parameter | L0 | L1 | L2 | L3 | L4 | L5 |
|---|---:|---:|---:|---:|---:|---:|
| Helicopter next-spawn uniform interval, seconds | 3.2–4.0 | 2.9–3.7 | 2.6–3.4 | 2.3–3.1 | 2.0–2.8 | 1.7–2.5 |
| Bomber next-spawn uniform interval, seconds | 24–30 | 21–27 | 18–24 | 15–21 | 12–18 | 10–16 |
| Helicopter speed, pixels/second | 90 | 98 | 106 | 114 | 122 | 130 |
| Bomber speed, pixels/second | 125 | 135 | 145 | 155 | 165 | 175 |
| Helicopter drop probability | 0.55 | 0.60 | 0.65 | 0.70 | 0.75 | 0.80 |

At session start, first helicopter delay is 120 ticks and first bomber delay is 1440 ticks. Each admitted helicopter has its drop x and Bernoulli result sampled at spawn. If the Bernoulli fails, crossing the sampled x does nothing and no child-release attempt exists. If it succeeds, the first movement segment whose directed path reaches or crosses the sampled integer-pixel x triggers exactly one parachutist attempt for phase 3 of the next tick; later position, leaving the trigger point, or parent removal/culling cannot create, cancel, or repeat an attempt. Each bomber analogously triggers exactly one bomb attempt on first directed segment intersection with x=[310,490]; after that trigger, later corridor occupancy, exit, or parent removal/culling cannot create, cancel, or repeat an attempt. Spawn intervals shown in seconds convert once to canonical integer ticks under the numeric rule. Schedules are deadline-based: after a successful spawn, sample the next interval using current L and set the next deadline from the current tick. If a subtype or global cap blocks a scheduled helicopter or bomber spawn, increment the matching denial counter and retry after exactly 60 ticks without consuming another RNG value. Existing deadlines are not resampled on a level change. The 60-tick retry applies only to scheduled aircraft spawns, never to parachutist or bomb releases.

For H2, a **threat** is any live helicopter, FREE_FALL/CANOPY_DESCENT/UNCONTROLLED_FALL body, bomber, or bomb at the phase-10 snapshot; canopies are part of a body, and cannon/projectiles/effects are not threats. A **threat-free interval** is a maximal run of consecutive phase-10 PLAYING snapshots with zero threats, beginning after the first helicopter creation and ending before a terminal snapshot; its duration is run_ticks/120. Spawn denials do not count as threats or pause the interval. A qualifying run supplies 72,000 consecutive PLAYING ticks after that first spawn; runs ending earlier are censored and cannot pass H2.

The interval/drop arithmetic is intentional but provisional: helicopter mean interval changes from 3.6 seconds at L0 to 2.1 seconds at L5, while drop probability rises 0.55 to 0.80, so expected parachutist release spacing before removals changes from about 6.55 seconds (3.6/0.55) to 2.625 seconds (2.1/0.80), a 2.49x pressure increase. Bomber mean interval changes from 27 seconds at L0 to 13 seconds at L5, a 2.08x pressure increase. With six survivors required on one side, symmetric no-defense expectation is roughly twelve total landings, so actual fairness is strongly sensitive to hitboxes, travel, player hits, and drop distribution; arithmetic alone does not establish fairness.

All numeric values are named, centralized constants. The values in this draft are exact candidate defaults, so implementation and RFC authors have no discretion to choose alternatives. Before PRD activation, balance support is analytical candidate justification only: reviewers verify endpoint arithmetic, monotonic pressure growth, caps, invariants, and internal consistency. No executable simulation, rendered playtest, or empirical balance result is a prerequisite to PRD activation or RFC readiness.

After guarded implementation, independent Prove Evidence must report (a) seeded simulation over at least 100 disclosed seeds with the canonical geometry/pipeline, including terminal-time, landings by side, threat gaps, bomb contacts, cap denials, and per-level population distributions; and (b) the five-person learnability playtest results. Both runs must identify one immutable candidate by exact build SHA-256, canonical configuration SHA-256, direction-lookup-table SHA-256, and canonical event-schema SHA-256; the Evidence must also record disclosed seed set, trace/stimulus identifiers, runtime manifests, reviewer identity, and raw-result digests. This is a mandatory post-implementation Prove gate before MVP acceptance or release. Failure of either part blocks acceptance/release and requires a controlled revision of the complete balance table in both PRD and RFC, a new implementation candidate with new digests, and a full rerun of both the 100-seed simulation and five-person protocol. Per-value hot fixes, environment overrides, unrecorded configuration changes, selective seed replacement, or silent tuning are prohibited.

## Deterministic RNG and Timing

- Simulation step is exactly 1/120 second. Rendering is capped at 60 FPS but never determines gameplay velocities, cooldowns, spawns, or collisions.
- A monotonic accumulator may process multiple simulation steps per render. Real elapsed contribution per rendered frame is clamped to 0.25 seconds to prevent an unbounded catch-up spiral. Clamped time is counted in diagnostics but not simulated.
- All timers and difficulty use integer simulation ticks. Decimal seconds convert once under the fixed-point round-half-away rule. Fire cooldown is exactly 22 ticks (11/60 second); acceptance is tick-exact.
- The sole gameplay PRNG is the fully specified PCG XSH RR 64/32 fixed-sequence generator below. All values are unsigned and intermediate state arithmetic wraps modulo 2^64. The fixed multiplier is 6364136223846793005 and fixed increment is 1442695040888963407. To initialize from the session seed: set `state=0`; execute one state transition and discard its output; set `state=(state+session_seed) mod 2^64`; execute one state transition and discard its output. For each `next_u32`, let `oldstate=state`; set `state=(oldstate*6364136223846793005+1442695040888963407) mod 2^64`; set `xorshifted=(((oldstate>>18) XOR oldstate)>>27) AND 0xffffffff`; set `rot=(oldstate>>59) AND 31`; return `((xorshifted>>rot) OR (xorshifted<<((-rot) AND 31))) AND 0xffffffff`. The two initialization transitions consume no gameplay sample and are identical on every platform.
- Unbiased bounded sampling for integer `n` in [1,2^32] computes `threshold=(2^32-n) mod n`, repeatedly consumes `r=next_u32()` while `r<threshold`, and returns `r mod n` for the first accepted draw. Every rejected raw draw is consumed. Inclusive integer range `[a,b]` returns `a+bounded(b-a+1)` and requires `0 <= b-a < 2^32`. No gameplay sampling converts a random value to floating point.
- Spawn-interval decimal endpoints are parsed as their exact base-10 rationals and independently converted to ticks as `round_half_away(endpoint_seconds*120)`; the lower and upper converted tick endpoints are both inclusive. The interval sample is `inclusive_integer(lower_tick, upper_tick)`. Thus, for example, helicopter L0 samples every integer tick in [384,480] and bomber L5 samples every integer tick in [1200,1920], with no continuous-time or floating-point draw.
- Each admitted successful helicopter spawn consumes samples in this exact order: next interval, direction, lane, drop x, drop decision. Direction samples `[0,1]`, where 0 means left-to-right and 1 means right-to-left. Lane samples `[0,2]`, mapping 0→70, 1→100, 2→130 pixels. Drop x samples the inclusive integer-pixel range `[160,640]`. Drop probability at L0–L5 is represented by numerator `[11,12,13,14,15,16]` over denominator 20; the Bernoulli succeeds exactly when `inclusive_integer(0,19) < numerator`. Each admitted successful bomber spawn consumes next interval and then direction under the same direction mapping. Initial fixed deadlines, deterministic bomb release, rendering, diagnostics, and visual effects consume no gameplay RNG.
- A capacity-denied helicopter or bomber spawn, player shot, parachutist release, or bomb release consumes zero `next_u32` outputs and cannot cache a partially sampled attribute. A denied scheduled helicopter or bomber spawn retains its due request and retries after exactly 60 ticks; only the later admitted success consumes the full entity-specific sequence above. A triggered parachutist or bomb opportunity always receives exactly one next-tick creation attempt. If that attempt is denied, the opportunity remains spent permanently, no retry/deadline is created, no later free capacity changes the outcome, and the parent continues normal movement/collision/culling if still live. The denied child creation consumes no gameplay RNG beyond the helicopter drop x and Bernoulli values already consumed at helicopter admission; bomber release itself and denial consume none. A bounded-sampler rejection is not a capacity denial and consumes each rejected raw output as specified. This zero-consumption denial rule applies at every level and is logged.
- Configurable base_seed is an unsigned 64-bit integer with default 1981. Session seed is (base_seed + session_index) modulo 2^64 and is expanded into PCG state only by the initialization procedure above. First session index is 0; each in-process restart increments it by one. Full application relaunch resets index to 0.
- Configuration is canonical UTF-8 JSON with object keys lexicographically sorted, no insignificant whitespace, integers only for gameplay quantities, lowercase Boolean/null tokens, and LF termination; SHA-256 of those bytes is the configuration digest.
- Canonical event output is UTF-8 JSON Lines with LF only and no BOM. Each event object has keys in this exact order: `v`, `tick`, `phase`, `ordinal`, `type`, `entity_seq`, `target_seq`, `payload`. Missing entity/target is JSON null; payload keys are lexicographically sorted; every gameplay numeric value is an integer Q unit, tick, count, score, enum, or digest string, never a float. Schema version is `v:1`. A final snapshot uses the same envelope with `type:"snapshot"` and sorted live entities by creation sequence. String enums and Unicode are emitted as their specified UTF-8 bytes without platform-dependent escaping.
- Diagnostic output records base seed, session index, effective session seed, PRNG algorithm identifier `pcg-xsh-rr-64-32-fixed-v1`, configuration digest, direction-table digest, canonical event-schema digest, exact build digest/revision, exact acceptance-manifest ID, and ordered events. Given identical recorded inputs, canonical JSONL must be byte-identical only across the exact M1–M3 manifest-tested baselines; other environments receive deterministic best effort but are outside the portability claim.
- Input events are assigned to the first simulation tick whose start time is not earlier than their monotonic capture timestamp; tests may inject tick-indexed inputs directly.

## Capacity, Cleanup, and Diagnostics

- Hard global cap: at most 200 active dynamic entities, counting projectiles, helicopters, parachutist bodies, bombers, and bombs; canopy is a component of one body and not an extra count. The cannon is static and excluded.
- Subtype caps: projectiles 60, helicopters 12, parachutist bodies 80, bombers 4, bombs 24. Global cap still applies first.
- A creation that would exceed either cap is denied, creates no partial entity, and increments exactly one matching counter: `global_cap_denied` when the global cap blocks it, otherwise `subtype_cap_denied` for its child/entity type. Global-cap precedence prevents double counting when both are saturated. Player shot denial is visible in diagnostics but has no required sound.
- Every denied child attempt emits exactly one canonical phase-3 event with `type:"child_release_denied"`; its payload contains `reason` (`global_cap` or `subtype_cap`), `parent_seq`, `child_type` (`parachutist` or `bomb`), and `attempt_tick`, while the envelope `tick` is the same attempt tick and `entity_seq`/`target_seq` are null because no child exists. The event increments the one matching cap-denial counter above. Per-child-type denial totals are derived by counting these canonical events and are not additional mutable gameplay counters. No release-success, spawn-denial, or retry event is emitted for that failed child attempt.
- Every dynamic entity is removed by the rules above. Diagnostics report current and peak total, per-type counts, the exact global/subtype denial counters, derived `child_release_denied` totals by child type and reason, culled entities, accumulator-clamped milliseconds, current FPS, rolling 10-second FPS, session average FPS, simulation tick/time, L, aircraft spawn deadlines, pending child-release attempt count, score, side counts, seed, and last terminal cause.
- F3 overlay is monospaced, readable over an opaque panel, and may be disabled without changing simulation. A machine-readable diagnostic log is required for automated verification; it must not contain personal data or network identifiers.
- A 10-minute diagnostic run must end with peak total <=200, no negative counts, no stale off-screen entities, no uncaught errors, and average rendered FPS >=58 on each supported baseline.

## UI and HUD

- START shows Operation Skyshield, objective, Left/Right, Space, Enter, Esc, the two independent overrun conditions, and a statement that a bomb hit also ends the session.
- PLAYING always shows Score at top-left, Left count / 6 and Right count / 6 at top-right, and difficulty L0–L5. The cannon and ground cannot be obscured by HUD.
- GAME_OVER overlays Game Over, one cause label, final score, Left and Right counts, Enter: Restart, and Esc: Exit. Frozen final entities may remain as background.
- Score and counters use minimum 20-pixel glyph height; primary prompts use minimum 28-pixel glyph height. Text and key shapes maintain at least 4.5:1 contrast against their backing panel.
- Hit, canopy-break, landing, difficulty-change, and loss feedback must have a visible shape, motion, or text cue lasting at least 150 ms. No required information is conveyed only by color or audio.
- No visual effect may flash more than three times per second. Screen shake, if considered later, is off by default and outside MVP.

## Original Art and IP Constraints

- All shipped graphics are newly authored from circles, rectangles, lines, and polygons. The unavoidable functional arrangement—stationary cannon near bottom center, ground below, airborne threats above—is not itself prohibited; review excludes copied or confusingly similar identifiable expression.
- Do not trace, import, recolor, or derive identifiable sprites, logos, title typography, audio, attract-screen artwork, decorative layout, animation timing, or distinctive non-functional arrangement from the 1981 title. Functional genre conventions may be used only with independently authored shapes, proportions, palette, typography, motion, and HUD treatment.
- Do not ship the word Sabotage or the original publisher/developer names in title, UI, executable/package identifier, marketing copy, or assets. Historical inspiration may appear only in internal planning context such as NOTE-001.
- Balance values in this PRD are independently selected. No original ROM, disassembly, screenshot, gameplay capture, source, or ripped asset is a build or test dependency.
- Every bundled font and optional sound must appear in the release asset manifest with path, SHA-256, author/source, creation or acquisition date, SPDX identifier or full license path, required attribution, redistribution/modification permission, and reviewer result. A system font additionally records exact family, OS baseline, and documented system-use basis; an unavailable or unlicensed font must fall back to a manifested compatible font. Newly authored sounds record author and project license. Third-party sound requires redistribution rights. If no sound ships, the manifest states `sound_assets: []`; silence leaves every requirement testable.

## Accessibility

- Keyboard-only operation is complete; no key chord is required, and held-key behavior is specified.
- Threat classes differ by silhouette and motion; side counters use explicit Left and Right text, not color alone.
- Core play and terminal cause remain understandable with audio muted or absent.
- Text contrast and size meet the UI rules above; diagnostics can be toggled to reduce clutter.
- The MVP does not claim screen-reader support, remapping, or reduced-motion settings; these are explicit out-of-scope limitations.

## Functional Requirements

- [ ] FR-001 — Journey 1: Player can launch into a fixed, non-resizable 800x600 START state that states controls, objective, and both loss classes.
- [ ] FR-002 — Journey 1: Player can start and restart with Enter and exit from any state with Esc or the window close action.
- [ ] FR-003 — Journey 1: Player can rotate the stationary cannon with Left/Right and fire from the exact 38-pixel barrel/42-pixel projectile origin using the canonical 22-tick cooldown.
- [ ] FR-004 — Journey 1: Player can encounter helicopters, parachutists, bombers, and bombs governed by the specified entity, one-shot child-release opportunity, cap-denial, and spawn rules.
- [ ] FR-005 — Journey 1: Player can receive the exact score, inclusive hitbox outcomes, canopy destruction transition, uncontrolled-fall behavior, and cleanup defined by the geometry, matrix, and total tick pipeline.
- [ ] FR-006 — Journey 1: Player can see independent Left and Right survivor counts determined at the y=552 crossing with the x=400 tie rule and lose when either reaches 6.
- [ ] FR-007 — Journey 1: Player loses when a live bomb contacts the cannon after projectile collisions and before ground crossing, with deterministic same-tick terminal precedence.
- [ ] FR-008 — Journey 1: Player can see current score, side counts, difficulty, visible event feedback, final cause, final score, and restart/exit prompts.
- [ ] FR-009 — Journey 2: Tester can configure centralized balance constants and base seed without changing game logic.
- [ ] FR-010 — Journey 2: Tester can reproduce a session with the specified PCG transition, unbiased integer samplers, exact spawn centers, one-shot child-release attempts and denials, canonical configuration/table/schema bytes, seed, and tick-indexed input trace as byte-identical v1 canonical JSONL on exact M1–M3 baselines.
- [ ] FR-011 — Journey 2: Tester can observe F3 and machine-readable diagnostics for timing, RNG, difficulty, performance, caps, entities, scores, exact denial counters, canonical child-release-denied events, pending releases, and transitions.
- [ ] FR-012 — Journey 2: Maintainer can run the documented application and test commands on every supported runtime/OS baseline without network or external game assets.
- [ ] FR-013 — Prove gate: Independent reviewers can execute the mandatory disclosed 100-seed simulation and five-person learnability protocol against one immutable digest-bound implemented candidate; MVP acceptance/release is blocked unless both pass, and any failure causes controlled complete-table PRD/RFC revision plus a full rerun.

## Non-Functional Requirements

- [ ] NFR-001 — Performance: System shall average at least 58 rendered FPS over a 10-minute run with a 60 FPS cap on every supported baseline, measured by diagnostic summary.
- [ ] NFR-002 — Capacity: System shall keep active dynamic entities at or below 200 and each subtype at or below its stated cap for every simulation tick; every blocked child attempt shall create no entity, increment exactly one reason counter, emit one specified denial event, and receive no retry, measured by assertions and telemetry.
- [ ] NFR-003 — Determinism: System shall produce byte-identical canonical v1 JSONL, including child-release trigger/denial order and payloads, for identical build, acceptance manifest, configuration, direction-table and event-schema digests, PCG algorithm identifier, seed, and tick inputs across three repeated runs on each exact M1–M3 baseline; denied child creation shall consume zero additional gameplay RNG, and untested environments are best-effort and outside this claim.
- [ ] NFR-004 — Responsiveness: System shall process aim/fire input on the next eligible 1/120-second tick and show a Game Over to Playing restart within 500 ms, measured by instrumented tests.
- [ ] NFR-005 — Stability: System shall complete a 10-minute seeded stress run with zero uncaught errors, zero negative entity counts, and zero active entities fully outside their permitted lifetime/bounds.
- [ ] NFR-006 — Accessibility: System shall present all required information through non-audio cues, non-color-only differentiation, text contrast >=4.5:1, primary text >=28 px, HUD text >=20 px, and flashes <=3 per second, verified by inspection and automated palette/timing checks where feasible.
- [ ] NFR-007 — Compatibility: System shall pass the acceptance suite on the three exact environment records in the signed release acceptance manifest; CPython/Pygame/OS variants not represented by a passing record are best-effort and not claimed supported.
- [ ] NFR-008 — Offline/privacy: System shall make zero network requests and persist zero personal data during launch, play, diagnostics, restart, and exit, verified by code inspection and a network-denied smoke run.
- [ ] NFR-009 — Provenance and original expression: System shall contain no copied/derived original-game code or identifiable expression, no prohibited brand strings in shipped surfaces, no original-material build/test dependency, and complete font/sound license records, verified by the Independent Original Expression and Provenance Review.
- [ ] NFR-010 — Window contract: System shall retain an 800x600 non-resizable window for the full application run, verified on all supported baselines.
- [ ] NFR-011 — Release integrity: System shall not be accepted or released until independent Prove Evidence passes both the 100-seed simulation and five-person protocol against the same exact build/configuration/direction-table/event-schema digest tuple; any changed tuple invalidates the prior gate.

## Supported Runtime and OS Test Matrix

Compatibility and cross-architecture replay claims apply only to three exact, passing environment records captured in the release acceptance manifest:

| Matrix ID | Required environment family | Architecture | Required runtime |
|---|---|---|---|
| M1 | Windows 11 23H2, exact edition/build/update revision recorded | x86_64 | CPython 3.12.10 and Pygame 2.6.1 |
| M2 | macOS 14 Sonoma, exact 14.x build recorded | Apple silicon arm64 | CPython 3.12.10 and Pygame 2.6.1 |
| M3 | Ubuntu 24.04.2 LTS, exact image/kernel/package revision recorded | x86_64 | CPython 3.12.10 and Pygame 2.6.1 |

For each record the manifest must include OS edition/version/build, architecture, kernel where applicable, CPython full version/build, Pygame 2.6.1, SDL and linked-library versions, display backend/driver, dependency lock digest, exact build SHA-256/revision, configuration digest, direction-lookup-table digest, canonical event-schema digest, PRNG algorithm identifier, test timestamp, and Evidence ID. A row is supported only after that exact record passes. “Or newer,” an unrecorded patch, another Pygame 2.6.x, CPython version, OS revision, Linux distribution, Intel macOS, or architecture is untested/best-effort until separately manifested and passed; the release must not imply range support.

## Acceptance Scenarios

### AC-01 Start and Controls
Given a fresh launch in START, when Enter is pressed once, then PLAYING begins at tick 0 with score 0, both counts 0, cannon angle -90, session index 0, and seed 1981; held Left/Right obey the inclusive rotation clamp, and shots accepted at tick t are rejected through t+21 and next accepted at t+22 from the 42-pixel origin.

### AC-02 Restart and Exit
Given GAME_OVER with entities and nonzero score, when Enter is pressed, then within 500 ms PLAYING has no prior entities, score/counts/timers reset, session index increments, and the next seed is derived; when Esc or window close occurs in any state, exit is clean.

### AC-03 Canopy Destruction
Given canonical body/canopy rectangles and a radius-3 projectile whose inclusive contact overlaps both on a tick that also reaches ground, when phases resolve, then phase-5 canopy priority awards 10 and removes projectile/canopy, the body becomes UNCONTROLLED_FALL, and phase-7 impact adds no count or score.

### AC-04 Direct Body Hits
Given one canonical 12x24 body in each of FREE_FALL, CANOPY_DESCENT, and UNCONTROLLED_FALL, when separate radius-3 projectiles make inclusive edge or interior contact in phase 5, then each body is removed, each awards 25, no later ground crossing occurs, and no side count changes.

### AC-05 Aircraft, Bomb, and Score
Given canonical live helicopter, bomber, and bomb hitboxes, when separate projectiles make inclusive contact, then they award 100, 250, and 50 respectively; already released children remain; a bomb hit by a projectile cannot contact the cannon later that tick; no other event changes score.

### AC-06 Landing Side and Instant
Given CANOPY_DESCENT bodies whose Q-unit centers represent x=399.999, x=400, and x=500 and whose previous bottoms are <552 while current bottoms are >=552, when phase 7 resolves, then the first increments Left and the other two Right exactly on that tick, each body is immediately removed, and no score is awarded.

### AC-07 Overrun Threshold
Given Left=5 and Right=5, when one left survivor lands, then Left becomes 6 and GAME_OVER cause is LEFT_OVERRUN on that tick; an equivalent right landing produces RIGHT_OVERRUN; combined counts below an individual 6 never cause loss.

### AC-08 Bomb Loss and Precedence
Given a bomb, projectile, cannon, and threshold-crossing body on one tick, when the projectile hits that bomb in phase 5, then it is absent from phase 6 and cannot cause BOMB; given a second live bomb contacts cannon in phase 6 while phase-7 side threshold events occur, then all score/count effects are retained and phase 9 shows BOMB by precedence.

### AC-09 Spawn Curve
Given a qualifying uninterrupted session and the specified PCG state, when ticks reach 7200, 14400, 21600, 28800, and 36000, then L changes exactly through L5; successful spawns use inclusive tick endpoints, direction/lane/drop/Bernoulli mappings, and entity-specific call order; capacity denials consume zero calls and retry scheduled aircraft after 60 ticks; sampler rejection consumes raw calls; H2 threat-free intervals use phase-10 snapshots; and the analytical helicopter/drop and bomber pressure ratios are reproduced.

### AC-09B Cap-saturated Child Releases
Given (a) a helicopter with a successful sampled drop decision whose movement triggers its sampled x while the parachutist subtype cap is saturated and (b) on a later independent trace, a bomber whose movement first intersects the drop corridor while the bomb subtype cap is saturated, when each pending release is processed in phase 3 of the next tick, then exactly one creation attempt occurs at the stored trigger center, no child is created, the parent opportunity remains permanently spent, no retry/deadline is created, exactly one `subtype_cap_denied` increment and one `child_release_denied` event with the specified parent/type/tick/reason occur, and no `next_u32` output is consumed beyond randomness already used to define the helicopter opportunity. When capacity becomes available and each parent continues beyond the trigger region or is later culled, no child or additional denial occurs. Repeating both cases with only the global cap saturated instead increments exactly one `global_cap_denied` and records reason `global_cap`.

### AC-10 Deterministic Replay
Given identical exact build, acceptance manifest, canonical configuration/direction-table/event-schema bytes and digests, PRNG identifier, base seed, session index, and tick inputs on each exact M1–M3 record, when three replays run, then PCG raw/bounded outcomes and complete v1 JSONL bytes—including exact aircraft spawn centers, spawn, collision, score, side, difficulty, cap, terminal events, and final snapshot—are identical across all nine runs.

### AC-11 Capacity and Performance
Given diagnostic mode and a 10-minute stress trace, when run on M1–M3, then average FPS is >=58, dynamic peak <=200, subtype peaks obey caps, no stale/out-of-bounds entity remains, and no uncaught error occurs.

### AC-12A Objective UI and Accessibility Checks
Given START, PLAYING, and GAME_OVER captures with audio absent, automated/recorded checks must inventory every required text/cue, measure text glyph height and contrast, count flashes in every rolling one-second window, and confirm no required state changes when audio is disabled. Pass requires 100% required items present, contrast >=4.5:1, HUD glyph height >=20 px, primary glyph height >=28 px, and no window with more than three flashes.

### AC-12B Silhouette Identification Protocol
A reviewer independent of implementation prepares randomized grayscale, hue-equalized still masks plus three-second motion clips for helicopter, parachutist body with/without canopy, bomber, bomb, projectile, and cannon, with labels/score/HUD hidden. Five eligible participants who have not seen the art key classify each sample from the complete class list. Every participant must correctly classify every class in either its still or motion sample; failures require art revision and a full rerun with rerandomized order. The Evidence records stimuli hashes, order, responses, reviewer, and results.

### AC-12C Independent Original Expression and Provenance Review
A named reviewer independent of implementation executes the **Independent Original Expression and Provenance Review (IOEPR)** against the release tree and asset manifest. Pass requires: zero prohibited shipped brand strings; zero original-game or unlicensed materials in repository/build/test inputs; source/design-history provenance for every graphic; complete font/sound license records; and a signed checklist finding no traced, imported, recolored, or confusingly similar identifiable sprite, logo, title typography, audio, attract-screen art, decorative layout, animation timing, or other distinctive non-functional expression. Bottom-center cannon/airborne-threat functional composition alone is not a failure. String scans and hashes are attached as objective aids but never substitute for the named human expression review.

### AC-13 Post-implementation Balance and Learnability Prove Gate
Given a guarded implemented candidate identified by exact build, canonical configuration, direction-lookup-table, and event-schema SHA-256 digests, when an independent evidence-gatherer runs at least 100 disclosed seeds and the exact five-person protocol, then both datasets and their raw-result digests must meet SC-02, SC-07, and FR-013 and record the identical candidate tuple before MVP acceptance/release. If either dataset fails, or any tuple member changes, acceptance remains blocked; the complete balance table must be revised through controlled PRD and RFC revisions, a new candidate built, and both datasets rerun in full. No seed substitution, selective rerun, per-value override, or silent tuning can pass this scenario.

## Dependencies

| Dependency | Type | Required status at lifecycle gate |
|---|---|---|
| NOTE-001 | Active product Brief | Remains active and linked based_on before PRD activation |
| Analytical balance review | Pre-activation specification support | Candidate endpoint arithmetic, monotonic pressure, caps, and invariants reviewed before PRD activation; no executable or playtest result required |
| Independent reviewer and Guardian | Governance | Fresh specification Evidence and PASS required before PRD activation; this is distinct from post-implementation empirical Prove Evidence |
| CPython 3.12.x | Runtime | Available on M1–M3 for Build/Prove |
| Pygame 2.6.1 | Runtime library | Exact version locked and recorded in each acceptance manifest record |
| Compatible project/system font | Presentation | Every font has complete release-manifest provenance/license record and fallback before release |
| Optional sound assets | Presentation | Empty sound list or complete author/license/redistribution records before release |
| OS/architecture access | Verification | One exact manifested, passing environment for each M1–M3 row during Prove |
| Guarded implemented candidate and independent participants/reviewer | Post-implementation Prove | Exact digest-bound candidate, 100 disclosed seeds, and five eligible participants available before MVP acceptance/release |

No service, account, network, database, original-game asset, or proprietary API is a dependency.

## Risks and Mitigations

| ID | Risk | Probability | Impact | Mitigation |
|---|---|---|---|---|
| R-01 | Candidate balance is dull, too short, or chaotic | Medium | High | Freeze exact candidate constants at PRD/RFC; require independent digest-bound 100-seed simulation and five-person playtest in post-implementation Prove before acceptance/release; on failure revise the complete PRD/RFC table and rerun both in full |
| R-02 | Frame-rate/architecture-dependent outcomes | Medium | High | 120 Hz integer ticks, Q-unit arithmetic, canonical direction table/serialization, and byte comparison on exact manifested M1–M3 records |
| R-03 | Ambiguous edge, canopy/body, or same-tick outcome | Low | High | Normative hitboxes, inclusive contact, total phase order, immediate-removal visibility, and AC-03–08 |
| R-04 | Entity accumulation degrades performance | Medium | High | Bounds/lifetime cleanup, subtype/global caps, denials, 10-minute diagnostics |
| R-05 | Identifiable expression or asset licensing is unsupported | Low | High | Neutral name, independent design history, complete font/sound manifest, silhouette protocol, and named IOEPR |
| R-06 | Bomb/drop patterns feel unavoidable | Medium | High | Use analytical range/invariant review before activation, then exact geometry/pipeline, hittable bombs, disclosed-seed telemetry, and five-person post-implementation Evidence; no MVP acceptance/release until the digest-bound gate passes |
| R-07 | Fixed seed reduces perceived variety | Low | Medium | Deterministic per-restart derived seeds while retaining reproducibility |
| R-08 | Cross-OS event timing or serialization differs | Medium | High | Exact acceptance manifests, integer tick assignment, canonical JSONL, digests, and byte comparison; untested versions explicitly best-effort |

## Observability and Verification Strategy

- Before PRD activation, balance verification is limited to analytical candidate justification: exact endpoint conversion, monotonic interval/probability pressure, caps, invariants, and internal consistency. It does not claim empirical fairness, simulation results, or playtest results.
- Unit-level verification covers state transitions, fixed-tick timers, PCG state/seed expansion test vectors, unbiased bounded rejection, interval endpoint inclusion, direction/lane/Bernoulli mappings, exact aircraft spawn centers, aircraft spawn deadlines, child-trigger persistence, exactly-once release attempts, permanent denial consumption, no-retry behavior after trigger exit/parent culling, zero additional RNG consumption, denial-event payload/order, exact counter precedence, target ordering, each matrix row, landing tie, and side thresholds.
- Integration verification replays tick-indexed traces through complete sessions, including simultaneous terminal events and restart.
- Matrix smoke verification covers launch, input, window contract, text rendering, clean exit, and dependency installation on M1–M3.
- Stress verification runs at least 10 simulated minutes per baseline and stores the diagnostic summary and normalized event digest.
- After guarded implementation, an independent evidence-gatherer runs the mandatory 100-seed suite over at least 100 disclosed seeds and records terminal-time, side landings, threat gaps, bomb contacts, cap denials, per-level populations, raw outputs, and result digests against one exact build/configuration/direction-table/event-schema digest tuple. This is Prove evidence for AC-13, not PRD-activation evidence.
- The five-person learnability protocol uses five adults who have not played, watched, tested, or read instructions for this build and have no prior access to the PRD; normal corrective lenses and ordinary keyboard use are allowed, and any accommodation is recorded. One moderator uses the same machine setup and script: “Use only what the game shows; please begin.” No coaching or definitions follow. The goal/loss timer starts on the first fully rendered START frame and stops when the participant states all three required facts: shoot airborne threats, six surviving landers on either Left or Right loses, and a bomb hitting the cannon loses. The hit timer starts on the first fully rendered PLAYING frame; before or while aiming/firing, the participant must name a target class, and the timer stops when their projectile destroys that intended target. Each timer runs once, with no rehearsal or reset. Pass requires at least 4 of 5 participants satisfy both <=60 ticks-equivalent seconds for explanation and <=30 seconds for intentional hit; Evidence records eligibility attestations, standardized script, exact build/configuration/direction-table/event-schema digest tuple, manifest, video or timestamp log, verbatim answer summary, named target, hit event tick, moderator, per-person result, and raw-result digest. This protocol runs only after implementation and must pass before MVP acceptance/release.
- Manual verification also executes AC-12B and AC-12C exactly. Objective UI checks execute AC-12A; subjective expression review is never inferred from a string scan alone.
- Every post-implementation acceptance Evidence item must identify exact build SHA-256/revision, OS/runtime versions, configuration digest, direction-lookup-table digest, canonical event-schema digest, PRNG identifier, seed set, trace/stimulus identifier, raw-result digest, result, and independent reviewer. The implementer must not certify its own Standard gate. Any candidate-identity change invalidates empirical Evidence for AC-13 and requires a full rerun.

## Rollout and Reversibility

MVP rollout is a versioned local source release with pinned-compatible dependency instructions, not a hosted deployment. After guarded Build, freeze one Prove candidate by exact build, configuration, direction-lookup-table, and event-schema SHA-256 digests, then run matrix checks, the independent 100-seed suite, and five-person protocol against that same tuple. Only a fully passing tuple may become the MVP candidate or be released. Failure withdraws the candidate and requires controlled complete-table PRD and RFC revision, a rebuilt tuple, and full rerun; silent tuning or carrying forward prior empirical results is prohibited. A later regression is reversed by withdrawing the candidate and returning to the last passing version tag and digest tuple; no data migration or user-state rollback is required because the MVP stores no persistent user data. Optional sound can be disabled only if the resulting release manifest/digests remain the tested tuple or the affected acceptance checks are rerun.

## Requirement Traceability to NOTE-001

| NOTE-001 obligation | Resolution |
|---|---|
| 800x600 local keyboard loop | FR-001–003, NFR-010, AC-01 |
| Cannon, helicopters, parachutists, bombers, bombs | Exact entity geometry and one-shot child-release/denial semantics, FR-004–005, AC-03–05, AC-09B |
| Destroyed canopy and uncontrolled fall | Matrix, FR-005, AC-03–04 |
| Independent side loss and exact centerline timing | Landing rules, FR-006, AC-06–07 |
| Bomb loss | Tick phases 5–9, FR-007, AC-08 |
| Score and collisions | Geometry/contact rules, total tick pipeline, matrix, FR-005/007, AC-03–08 |
| Growth in attack pressure | Pre-activation analytical candidate justification, threat-free semantics, FR-004/011/013, AC-09, and post-implementation digest-bound AC-13 Prove gate |
| Configurable deterministic timing/RNG | Q-unit/tick rules, PCG XSH RR transition/seed expansion, unbiased integer and endpoint/Bernoulli mappings, zero-consumption one-shot child denial, exact aircraft spawn centers, canonical JSONL/schema digest, FR-003/009–011, NFR-003, AC-01/09/09B/10 |
| Entity cap and 10-minute stability | Capacity rules and child-release denial event/counter contract, FR-011, NFR-001/002/005, AC-09B/11 |
| Restart and exit | State table, FR-002, AC-02 |
| HUD and diagnostics | UI/Observability, FR-008/011 |
| Original art and IP safety | Expression/provenance constraints, NFR-009, AC-12B–C |
| Accessibility without audio/color dependence | Accessibility, NFR-006, AC-12A–B |
| CPython/Pygame/OS matrix | Exact manifest-tested matrix, FR-012, NFR-003/007, AC-10–11 |
| No implementation before guarded lifecycle | Draft status, dependencies, governance; empirical balance/playtest proof occurs only after guarded Build in Prove and before acceptance/release |

## Unresolved Assumptions

There are no unresolved gameplay-rule semantics downstream of NOTE-001: geometry, contact, ordering, timing, PCG state and sampling, exact aircraft spawn coordinates, serialization, and candidate defaults are exact. Optional audio may be absent with an explicit empty manifest. Before activation, balance support is analytical candidate justification only. Balance fitness remains a mandatory post-implementation Evidence question: before MVP acceptance/release, the independent digest-bound 100-seed simulation and five-person protocol must support the complete exact table; failure requires controlled complete-table PRD/RFC revision, a new candidate tuple, and full rerun with no silent tuning.















