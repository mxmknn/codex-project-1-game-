---
depth: tactical
id: EVID-051
kind: evidence
links:
- target: ADR-002
  relation: informs
status: active
title: Fresh ADR-002 full snapshot-events schema cascade oracle
---

# EVID-051: Fresh ADR-002 Full Snapshot/Events Schema Cascade Oracle

## Structured Fields

evidence_type: independent_adr_full_schema_cascade_oracle
verdict: supports
congruence_level: 3
confidence: 0.997
parent_id: ADR-002

## Evidence Identity and Frozen Scope

reviewer_identity: phase0-oracle/20260803-b
reviewer_role: independent non-coder Oracle / ADI reviewer
generator_identity: independent-oracle/adr002-full-cascade-v2
target_artifact_id: ADR-002
target_artifact_status: draft
target_artifact_depth: standard
target_updated_at: 2026-08-03T19:55:30.611682+00:00
active_prd_id: PRD-001
active_prd_status: active
active_prd_updated_at: 2026-08-01T22:32:40.828745+00:00
active_rfc_id: RFC-003
active_rfc_status: active
active_rfc_updated_at: 2026-08-02T11:22:22.597423+00:00
baseline_oracle_id: EVID-043
stale_oracle_id: EVID-049
review_verdict: PASS_ORACLE_CLOSURE
candidate_conformance_status: BLOCKED_UNTIL_ATOMIC_CASCADE
selected_hypothesis: Hypothesis 1 — source-first D2 amendment mechanically changes both snapshot-v1 and events-v1 and exactly four pack payloads

This fresh independent oracle is bound to repaired draft ADR-002 revision exactly `2026-08-03T19:55:30.611682+00:00`, active PRD-001/RFC-003, and EVID-043's complete 84-row baseline. It supersedes EVID-049's snapshot-only derivation for this decision. The reviewer and generator identities are distinct from the ADR author, implementation coder, Guardian, candidate verifier, and each other. Expected bytes were derived from the normative RFC generator and ADR edit only, never from candidate output.

The only repository mutation authorized by this run is this new draft Evidence and its `informs` relation to ADR-002. No product source, test, resource, ADR, RFC, PRD, pipeline, phase, score, activation, or Build lock was changed. `forgeplan reason ADR-002` was attempted, but no external LLM is configured; the explicit competing-hypothesis analysis below was therefore recorded from reproducible measurements.

## Runtime and Source Binding

Exact invocation prefix:

```text
DYLD_FRAMEWORK_PATH=/tmp/operation-skyshield-python-3.12.10/isolated/Library/Frameworks /tmp/operation-skyshield-python-3.12.10/isolated/Library/Frameworks/Python.framework/Versions/3.12/bin/python3.12
```

Verified runtime:

```text
3.12.10 (v3.12.10:0cc81280367, Apr  8 2025, 08:46:59) [Clang 13.0.0 (clang-1300.0.29.30)]
CPython 3.12.10 arm64
macosx-10.13-universal2
```

The exact RFC Appendix-A source was amended before any `snapshot`, events branch, `docs`, encoding, or output construction. The sole logical edit adds `"child_vel_x_q":I64` to `pending`. The amended source is **9989 UTF-8/LF bytes**, SHA-256 **`2ac0fe273833bae7e959be981d7b06b3f960ead9143c572618764f815517a5ca`**, and is embedded verbatim in Appendix A. The complete pack generator is 32074 bytes, SHA-256 `ca3483741b69ab1879f8f9b7af69d598d03291a0c4707b884280c6b282014a1e`, and is embedded in Appendix H.

## Finding 1 — All five schema outputs

Executing the amended source under the bound runtime produced:

| schema | bytes | SHA-256 | versus RFC-003/EVID-043 |
|---|---:|---|---|
| `config-v1.json` | 6951 | `22e96a738b89c87bf47c1c108a13c7900f48eacfdb1562a5468c6f1696e43c80` | unchanged |
| `events-v1.json` | 25063 | `c88f5d2d6ed387ad21ae22afd4a22c1c932cd749df0eefdfb30d8b8f72f86fb3` | changed |
| `fixture-manifest-v1.json` | 907 | `d30fda3f1aa2630784d175c63b312455c6fa5dbe70f8bdbbf9060e7266a651d3` | unchanged |
| `snapshot-v1.json` | 8827 | `795848a402ae8044c8a7d75a4c9e74376b41af1081c22f7066e661739b36b273` | changed |
| `trace-v1.json` | 992 | `7e644bfd6984a43d45fbee4c78d47b64e3fcc2f2de517c62a8154171b372e2ac` | unchanged |

The 112-byte logical pending-schema expansion appears once in snapshot-v1 and once inside events-v1's `snapshot` branch. Both new documents require canonical pending order `attempt_tick,child_kind,child_vel_x_q,parent_seq,trigger_x_q,trigger_y_q`; `child_vel_x_q` is signed I64, required, non-nullable, and has no default. The config, fixture-manifest schema, and trace schema are byte-identical to EVID-043.

All five exact schema byte strings are base64-bound in Appendix B. In particular:

- snapshot-v1: **8827 bytes**, SHA-256 **`795848a402ae8044c8a7d75a4c9e74376b41af1081c22f7066e661739b36b273`**;
- events-v1: **25063 bytes**, SHA-256 **`c88f5d2d6ed387ad21ae22afd4a22c1c932cd749df0eefdfb30d8b8f72f86fb3`**.

## Finding 2 — Complete affected fixture and manifest cascade

The fresh 84-row pack has:

- rows: **84**;
- materialized bytes excluding the five externally bound schema rows: **45435**;
- canonical manifest: **21615 bytes**;
- manifest SHA-256: **`11541143207f93a3b8ee97d9d04f3a70b39fa425a929a3af7b5b6c2135f29536`**;
- unique paths/digests: 84/84;
- raw payload digests byte-identical to EVID-043: **80**.

Exactly four fixture payload digests change:

| path | EVID-043 SHA-256 | fresh ADR-002 SHA-256 |
|---|---|---|
| `fixtures/errors/record-index-boundaries.json` | `f4745de185975ea56b6aee5700784407166c9bb877b99bc38f470839f5a5a21d` | `85ee4b51d48cf6ed3a8e8eeef568f526b88882a7dd37b08b73fecc1dc3afa76f` |
| `fixtures/gameplay/playing-exit-later-shared.jsonl` | `01c3382cdedbfd982830765c4f9533c07a6c1da8b908660c081fcd545aa16b34` | `c9a3e836edd71f9c6930502f0fc5e1407bb19833848993fdaef3e41be948b355` |
| `fixtures/schemas/events-v1.json` | `7343916ba3519313793151eaec6a0cdedb06750d0abe16c4480d8ad20b579169` | `c88f5d2d6ed387ad21ae22afd4a22c1c932cd749df0eefdfb30d8b8f72f86fb3` |
| `fixtures/schemas/snapshot-v1.json` | `aacbef7b7c1ddd9c6b1dbe19e1de6dff456f75b93d30eaa55dc33e7d80577049` | `795848a402ae8044c8a7d75a4c9e74376b41af1081c22f7066e661739b36b273` |

The `playing-exit-later-shared.jsonl` snapshot event is the sole EVID-043 payload with a non-empty pending array; it is 1203 bytes and binds `child_vel_x_q:68267`. Empty-pending snapshots and `full-replay-short.jsonl` remain byte-identical, so no other gameplay/replay fixture changes. The boundary fixture changes for D3. Both schema fixture rows change because D2 mechanically changes both documents. Appendix C carries the exact full manifest; Appendix D carries exact materialized bytes for the two non-schema changed fixtures.

## Finding 3 — Packaged/fixture copies and CandidateIdentity cascade

After freezing expectations, a read-only audit found the current candidate copies still on the old tuple:

| candidate path | observed bytes | observed SHA-256 | required action after authorization |
|---|---:|---|---|
| `src/operation_skyshield/resources/schemas/events-v1.json` | 24951 | `7343916ba3519313793151eaec6a0cdedb06750d0abe16c4480d8ad20b579169` | REPLACE |
| `src/operation_skyshield/resources/fixtures/schemas/events-v1.json` | 24951 | `7343916ba3519313793151eaec6a0cdedb06750d0abe16c4480d8ad20b579169` | REPLACE |
| `src/operation_skyshield/resources/schemas/snapshot-v1.json` | 8715 | `aacbef7b7c1ddd9c6b1dbe19e1de6dff456f75b93d30eaa55dc33e7d80577049` | REPLACE |
| `src/operation_skyshield/resources/fixtures/schemas/snapshot-v1.json` | 8715 | `aacbef7b7c1ddd9c6b1dbe19e1de6dff456f75b93d30eaa55dc33e7d80577049` | REPLACE |

Therefore a candidate cannot currently claim conformance. When ADR-002 is guarded and implementation is authorized, both packaged paths and both fixture-copy paths must become byte-identical to Appendix B's new events/snapshot bytes. Source/editable and clean-wheel copies must rehash to those same values.

CandidateIdentity must bind this exact digest-field subset atomically:

```text
event_schema_digest=c88f5d2d6ed387ad21ae22afd4a22c1c932cd749df0eefdfb30d8b8f72f86fb3
snapshot_schema_digest=795848a402ae8044c8a7d75a4c9e74376b41af1081c22f7066e661739b36b273
fixture_manifest_digest=11541143207f93a3b8ee97d9d04f3a70b39fa425a929a3af7b5b6c2135f29536
```

Appendix F freezes that canonical three-field binding vector as 276 bytes, SHA-256 `a1e4afd13a09a59d2fb853dbedd0d6b312d6e37f07d81088437cc9aadcc81e4a`. This is a required subset binding, not a replacement for CandidateIdentity's other RFC-required members. Any mixed old/new events, snapshot, fixture manifest, or CandidateIdentity tuple is inadmissible and invalidates earlier candidate/Prove evidence.

## Finding 4 — D1 exact velocity vectors

Appendix E freezes right-going Bomb `[68267,0]`, left-going Bomb `[-68267,0]`, and Parachutist `[0,65536]` parent-absent admission vectors. The canonical vector document is 520 bytes, SHA-256 `bdb2160f0d5b75a7845aea8ef55ba0a780841a38b7239c5c497ba1a15f126604`. These demonstrate that signed captured state, not parent lookup, reconstruction, or zero fallback, controls admission.

## Finding 5 — D3 exact 67108864 boundary vectors

The generator physically instantiated the production prefixes under CPython:

| raw input | size-gate result |
|---|---|
| exactly 67108864 bytes, zero LF | PASS and continue to the next validator |
| 67108865 bytes, zero LF | `TRACE_SIZE_LIMIT`, record_index 1 |
| 67108865 bytes, one LF among first L bytes | `TRACE_SIZE_LIMIT`, record_index 2 |
| 67108865 bytes, two LF among first L bytes | `TRACE_SIZE_LIMIT`, record_index 3 |

At byte L+1, BOM-prefix, CR, invalid UTF-8, LF/blank, and JSON-object-opener variants all lose to `TRACE_SIZE_LIMIT`; the over-limit byte is not decoded and does not itself contribute to the index. Appendix D's boundary fixture is 1747 bytes, SHA-256 `85ee4b51d48cf6ed3a8e8eeef568f526b88882a7dd37b08b73fecc1dc3afa76f`.

## Abduction — Competing Hypotheses

### Hypothesis 1 — Source-first amendment necessarily changes both schemas and four pack payloads

Prediction: snapshot-v1 and events-v1 each grow by the embedded pending-schema delta; their fixture rows, the sole non-empty pending snapshot event, and D3 boundary fixture change; 80 other payloads remain stable.

Result: every prediction survived. This is the selected explanation.

### Hypothesis 2 — events-v1 can retain its old bytes while snapshot-v1 changes

Prediction: the events generator copies or references snapshot externally rather than embedding it.

Result: falsified. RFC Appendix A calls `ev("snapshot",[0,10],snapshot)` before events encoding, embedding the complete amended object. Direct raw output changes from 24951 to 25063 bytes and to digest `c88f5d...86fb3`.

### Hypothesis 3 — Every snapshot/replay fixture changes after a required pending member is added

Prediction: empty `pending_releases:[]` payloads acquire bytes.

Result: falsified. Only serialized pending objects gain the member. Direct comparison leaves 80 payload digests unchanged, including every empty-pending snapshot and the short replay.

### Hypothesis 4 — Updating resource files without CandidateIdentity and manifest cascade is sufficient

Prediction: a mixed tuple can still identify the same candidate.

Result: falsified by ADR D2 and RFC CandidateIdentity semantics. Both schema digest fields and the changed fixture-manifest digest are identity-changing bindings; all three must move atomically.

### Hypothesis 5 — D3 failure precedence depends on the over-limit byte's contents

Prediction: BOM/CR/UTF-8/blank/JSON errors at L+1 can win or alter record index.

Result: falsified by physical constructions. Size rejection runs first and index depends only on LF count within the first L bytes.

## Induction — Verdict

**PASS / supports at CL3 for oracle closure.** Repaired ADR-002 is now independently byte-complete for D1/D2/D3. **Candidate conformance remains BLOCKED** until guarded authorization permits atomic replacement of both packaged schemas, both fixture copies, affected fixture/manifest resources, and CandidateIdentity bindings. This draft Evidence does not activate ADR-002, override active RFC-003, authorize implementation, certify a candidate, or substitute for Guardian review.

## Congruence Level Justification

CL3 applies because this rerun uses the exact repaired ADR revision, active parent PRD/RFC, exact normative Appendix-A source, exact mandated interpreter/framework/architecture, complete EVID-043 pack, physical D3 inputs, direct base64/raw-byte hashing, and path-by-path comparison without candidate-generated expectations.

## Appendix A — Exact amended RFC Appendix-A generator source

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
pending=obj({"attempt_tick":NN,"child_kind":enum("PARACHUTIST","BOMB"),"child_vel_x_q":I64,"parent_seq":NN,"trigger_x_q":I64,"trigger_y_q":I64})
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

## Appendix B — Exact five schema documents (base64)

### config-v1.json — 6951 bytes — `22e96a738b89c87bf47c1c108a13c7900f48eacfdb1562a5468c6f1696e43c80`

```base64
eyIkaWQiOiJ1cm46b3BlcmF0aW9uLXNreXNoaWVsZDpzY2hlbWE6Y29uZmlnLXYxIiwiJHNjaGVtYSI6Imh0dHBzOi8vanNvbi1zY2hlbWEub3JnL2RyYWZ0LzIwMjAtMTIvc2NoZW1hIiwiYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7ImNhbm5vbiI6eyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiYW5nbGVfZGVmYXVsdF9kZWciOnsiY29uc3QiOi05MH0sImFuZ2xlX21heF9kZWciOnsiY29uc3QiOi0xNX0sImFuZ2xlX21pbl9kZWciOnsiY29uc3QiOi0xNjV9LCJiYXJyZWxfbGVuZ3RoX3EiOnsiY29uc3QiOjI0OTAzNjh9LCJuZXh0X2ZpcmVfaW5pdGlhbF90aWNrIjp7ImNvbnN0IjowfSwicGl2b3RfeF9xIjp7ImNvbnN0IjoyNjIxNDQwMH0sInBpdm90X3lfcSI6eyJjb25zdCI6MzYxNzU4NzJ9LCJwcm9qZWN0aWxlX29yaWdpbl9xIjp7ImNvbnN0IjoyNzUyNTEyfSwicm90YXRpb25fZGVnX3Blcl90aWNrIjp7ImNvbnN0IjoxfX0sInJlcXVpcmVkIjpbInBpdm90X3hfcSIsInBpdm90X3lfcSIsImFuZ2xlX2RlZmF1bHRfZGVnIiwiYW5nbGVfbWluX2RlZyIsImFuZ2xlX21heF9kZWciLCJyb3RhdGlvbl9kZWdfcGVyX3RpY2siLCJiYXJyZWxfbGVuZ3RoX3EiLCJwcm9qZWN0aWxlX29yaWdpbl9xIiwibmV4dF9maXJlX2luaXRpYWxfdGljayJdLCJ0eXBlIjoib2JqZWN0In0sImRpZmZpY3VsdHkiOnsiYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7Im1heF9sZXZlbCI6eyJjb25zdCI6NX0sInRpY2tzX3Blcl9sZXZlbCI6eyJjb25zdCI6NzIwMH19LCJyZXF1aXJlZCI6WyJ0aWNrc19wZXJfbGV2ZWwiLCJtYXhfbGV2ZWwiXSwidHlwZSI6Im9iamVjdCJ9LCJlbnRpdHlfY2FwcyI6eyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiYm9tYiI6eyJjb25zdCI6MjR9LCJib21iZXIiOnsiY29uc3QiOjR9LCJnbG9iYWwiOnsiY29uc3QiOjIwMH0sImhlbGljb3B0ZXIiOnsiY29uc3QiOjEyfSwicGFyYWNodXRpc3QiOnsiY29uc3QiOjgwfSwicHJvamVjdGlsZSI6eyJjb25zdCI6NjB9fSwicmVxdWlyZWQiOlsiZ2xvYmFsIiwicHJvamVjdGlsZSIsImhlbGljb3B0ZXIiLCJwYXJhY2h1dGlzdCIsImJvbWJlciIsImJvbWIiXSwidHlwZSI6Im9iamVjdCJ9LCJnZW9tZXRyeSI6eyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiYm9keV9oYWxmX2hfcSI6eyJjb25zdCI6Nzg2NDMyfSwiYm9keV9oYWxmX3dfcSI6eyJjb25zdCI6MzkzMjE2fSwiYm9tYl9yYWRpdXNfcSI6eyJjb25zdCI6MzkzMjE2fSwiYm9tYmVyX2hhbGZfaF9xIjp7ImNvbnN0Ijo5MTc1MDR9LCJib21iZXJfaGFsZl93X3EiOnsiY29uc3QiOjIzNTkyOTZ9LCJjYW5ub25faGFsZl9oX3EiOnsiY29uc3QiOjc4NjQzMn0sImNhbm5vbl9oYWxmX3dfcSI6eyJjb25zdCI6MTgzNTAwOH0sImNhbm5vbl9vZmZzZXRfeV9xIjp7ImNvbnN0Ijo3ODY0MzJ9LCJjYW5vcHlfaGFsZl9oX3EiOnsiY29uc3QiOjM5MzIxNn0sImNhbm9weV9oYWxmX3dfcSI6eyJjb25zdCI6OTgzMDQwfSwiY2Fub3B5X29mZnNldF95X3EiOnsiY29uc3QiOi0xNTcyODY0fSwiY2VudGVybGluZV94X3EiOnsiY29uc3QiOjI2MjE0NDAwfSwiZ3JvdW5kX3lfcSI6eyJjb25zdCI6MzYxNzU4NzJ9LCJoZWxpY29wdGVyX2hhbGZfaF9xIjp7ImNvbnN0Ijo3ODY0MzJ9LCJoZWxpY29wdGVyX2hhbGZfd19xIjp7ImNvbnN0IjoyMDk3MTUyfSwicHJvamVjdGlsZV9yYWRpdXNfcSI6eyJjb25zdCI6MTk2NjA4fX0sInJlcXVpcmVkIjpbImdyb3VuZF95X3EiLCJjZW50ZXJsaW5lX3hfcSIsImNhbm5vbl9oYWxmX3dfcSIsImNhbm5vbl9oYWxmX2hfcSIsImNhbm5vbl9vZmZzZXRfeV9xIiwicHJvamVjdGlsZV9yYWRpdXNfcSIsImhlbGljb3B0ZXJfaGFsZl93X3EiLCJoZWxpY29wdGVyX2hhbGZfaF9xIiwiYm9keV9oYWxmX3dfcSIsImJvZHlfaGFsZl9oX3EiLCJjYW5vcHlfaGFsZl93X3EiLCJjYW5vcHlfaGFsZl9oX3EiLCJjYW5vcHlfb2Zmc2V0X3lfcSIsImJvbWJlcl9oYWxmX3dfcSIsImJvbWJlcl9oYWxmX2hfcSIsImJvbWJfcmFkaXVzX3EiXSwidHlwZSI6Im9iamVjdCJ9LCJwcm9qZWN0aWxlIjp7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJjb29sZG93bl90aWNrcyI6eyJjb25zdCI6MjJ9LCJsaWZldGltZV90aWNrcyI6eyJjb25zdCI6MjQwfSwic3BlZWRfcV9wZXJfdGljayI6eyJjb25zdCI6MjgzOTg5fX0sInJlcXVpcmVkIjpbInNwZWVkX3FfcGVyX3RpY2siLCJjb29sZG93bl90aWNrcyIsImxpZmV0aW1lX3RpY2tzIl0sInR5cGUiOiJvYmplY3QifSwicm5nIjp7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJhbGdvcml0aG0iOnsiY29uc3QiOiJwY2cteHNoLXJyLTY0LTMyLWZpeGVkLXYxIn0sImJhc2Vfc2VlZCI6eyJtYXhpbXVtIjoxODQ0Njc0NDA3MzcwOTU1MTYxNSwibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifX0sInJlcXVpcmVkIjpbImJhc2Vfc2VlZCIsImFsZ29yaXRobSJdLCJ0eXBlIjoib2JqZWN0In0sInNjaGVtYV92ZXJzaW9uIjp7ImNvbnN0IjoxfSwic3Bhd24iOnsiYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7ImJvZHlfZnJlZV9mYWxsX3FfcGVyX3RpY2siOnsiY29uc3QiOjY1NTM2fSwiYm9tYl9hY2NlbF9xX3Blcl90aWNrMiI6eyJjb25zdCI6MTAwMX0sImJvbWJlcl9jb3JyaWRvcl94X3EiOnsiaXRlbXMiOmZhbHNlLCJtYXhJdGVtcyI6MiwibWluSXRlbXMiOjIsInByZWZpeEl0ZW1zIjpbeyJjb25zdCI6MjAzMTYxNjB9LHsiY29uc3QiOjMyMTEyNjQwfV0sInR5cGUiOiJhcnJheSJ9LCJib21iZXJfaW50ZXJ2YWxfdGlja3MiOnsiaXRlbXMiOmZhbHNlLCJtYXhJdGVtcyI6NiwibWluSXRlbXMiOjYsInByZWZpeEl0ZW1zIjpbeyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjoyLCJtaW5JdGVtcyI6MiwicHJlZml4SXRlbXMiOlt7ImNvbnN0IjoyODgwfSx7ImNvbnN0IjozNjAwfV0sInR5cGUiOiJhcnJheSJ9LHsiaXRlbXMiOmZhbHNlLCJtYXhJdGVtcyI6MiwibWluSXRlbXMiOjIsInByZWZpeEl0ZW1zIjpbeyJjb25zdCI6MjUyMH0seyJjb25zdCI6MzI0MH1dLCJ0eXBlIjoiYXJyYXkifSx7Iml0ZW1zIjpmYWxzZSwibWF4SXRlbXMiOjIsIm1pbkl0ZW1zIjoyLCJwcmVmaXhJdGVtcyI6W3siY29uc3QiOjIxNjB9LHsiY29uc3QiOjI4ODB9XSwidHlwZSI6ImFycmF5In0seyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjoyLCJtaW5JdGVtcyI6MiwicHJlZml4SXRlbXMiOlt7ImNvbnN0IjoxODAwfSx7ImNvbnN0IjoyNTIwfV0sInR5cGUiOiJhcnJheSJ9LHsiaXRlbXMiOmZhbHNlLCJtYXhJdGVtcyI6MiwibWluSXRlbXMiOjIsInByZWZpeEl0ZW1zIjpbeyJjb25zdCI6MTQ0MH0seyJjb25zdCI6MjE2MH1dLCJ0eXBlIjoiYXJyYXkifSx7Iml0ZW1zIjpmYWxzZSwibWF4SXRlbXMiOjIsIm1pbkl0ZW1zIjoyLCJwcmVmaXhJdGVtcyI6W3siY29uc3QiOjEyMDB9LHsiY29uc3QiOjE5MjB9XSwidHlwZSI6ImFycmF5In1dLCJ0eXBlIjoiYXJyYXkifSwiYm9tYmVyX3NwYXduX3hfbHRyX3EiOnsiY29uc3QiOi0yMzU5Mjk3fSwiYm9tYmVyX3NwYXduX3hfcnRsX3EiOnsiY29uc3QiOjU0Nzg4MDk2fSwiYm9tYmVyX3NwZWVkX3FfcGVyX3RpY2siOnsiaXRlbXMiOmZhbHNlLCJtYXhJdGVtcyI6NiwibWluSXRlbXMiOjYsInByZWZpeEl0ZW1zIjpbeyJjb25zdCI6NjgyNjd9LHsiY29uc3QiOjczNzI4fSx7ImNvbnN0Ijo3OTE4OX0seyJjb25zdCI6ODQ2NTF9LHsiY29uc3QiOjkwMTEyfSx7ImNvbnN0Ijo5NTU3M31dLCJ0eXBlIjoiYXJyYXkifSwiYm9tYmVyX3lfcSI6eyJjb25zdCI6MjYyMTQ0MH0sImNhbm9weV9kZXNjZW50X3FfcGVyX3RpY2siOnsiY29uc3QiOjMwMDM3fSwiY2Fub3B5X29wZW5feV9xIjp7ImNvbnN0IjoxMjQ1MTg0MH0sImRlbmllZF9haXJjcmFmdF9yZXRyeV90aWNrcyI6eyJjb25zdCI6NjB9LCJoZWxpY29wdGVyX2Ryb3BfZGVub21pbmF0b3IiOnsiY29uc3QiOjIwfSwiaGVsaWNvcHRlcl9kcm9wX251bWVyYXRvciI6eyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjo2LCJtaW5JdGVtcyI6NiwicHJlZml4SXRlbXMiOlt7ImNvbnN0IjoxMX0seyJjb25zdCI6MTJ9LHsiY29uc3QiOjEzfSx7ImNvbnN0IjoxNH0seyJjb25zdCI6MTV9LHsiY29uc3QiOjE2fV0sInR5cGUiOiJhcnJheSJ9LCJoZWxpY29wdGVyX2Ryb3BfeF9weCI6eyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjoyLCJtaW5JdGVtcyI6MiwicHJlZml4SXRlbXMiOlt7ImNvbnN0IjoxNjB9LHsiY29uc3QiOjY0MH1dLCJ0eXBlIjoiYXJyYXkifSwiaGVsaWNvcHRlcl9pbnRlcnZhbF90aWNrcyI6eyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjo2LCJtaW5JdGVtcyI6NiwicHJlZml4SXRlbXMiOlt7Iml0ZW1zIjpmYWxzZSwibWF4SXRlbXMiOjIsIm1pbkl0ZW1zIjoyLCJwcmVmaXhJdGVtcyI6W3siY29uc3QiOjM4NH0seyJjb25zdCI6NDgwfV0sInR5cGUiOiJhcnJheSJ9LHsiaXRlbXMiOmZhbHNlLCJtYXhJdGVtcyI6MiwibWluSXRlbXMiOjIsInByZWZpeEl0ZW1zIjpbeyJjb25zdCI6MzQ4fSx7ImNvbnN0Ijo0NDR9XSwidHlwZSI6ImFycmF5In0seyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjoyLCJtaW5JdGVtcyI6MiwicHJlZml4SXRlbXMiOlt7ImNvbnN0IjozMTJ9LHsiY29uc3QiOjQwOH1dLCJ0eXBlIjoiYXJyYXkifSx7Iml0ZW1zIjpmYWxzZSwibWF4SXRlbXMiOjIsIm1pbkl0ZW1zIjoyLCJwcmVmaXhJdGVtcyI6W3siY29uc3QiOjI3Nn0seyJjb25zdCI6MzcyfV0sInR5cGUiOiJhcnJheSJ9LHsiaXRlbXMiOmZhbHNlLCJtYXhJdGVtcyI6MiwibWluSXRlbXMiOjIsInByZWZpeEl0ZW1zIjpbeyJjb25zdCI6MjQwfSx7ImNvbnN0IjozMzZ9XSwidHlwZSI6ImFycmF5In0seyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjoyLCJtaW5JdGVtcyI6MiwicHJlZml4SXRlbXMiOlt7ImNvbnN0IjoyMDR9LHsiY29uc3QiOjMwMH1dLCJ0eXBlIjoiYXJyYXkifV0sInR5cGUiOiJhcnJheSJ9LCJoZWxpY29wdGVyX2xhbmVzX3lfcSI6eyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjozLCJtaW5JdGVtcyI6MywicHJlZml4SXRlbXMiOlt7ImNvbnN0Ijo0NTg3NTIwfSx7ImNvbnN0Ijo2NTUzNjAwfSx7ImNvbnN0Ijo4NTE5NjgwfV0sInR5cGUiOiJhcnJheSJ9LCJoZWxpY29wdGVyX3NwYXduX3hfbHRyX3EiOnsiY29uc3QiOi0yMDk3MTUzfSwiaGVsaWNvcHRlcl9zcGF3bl94X3J0bF9xIjp7ImNvbnN0Ijo1NDUyNTk1Mn0sImhlbGljb3B0ZXJfc3BlZWRfcV9wZXJfdGljayI6eyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjo2LCJtaW5JdGVtcyI6NiwicHJlZml4SXRlbXMiOlt7ImNvbnN0Ijo0OTE1Mn0seyJjb25zdCI6NTM1MjF9LHsiY29uc3QiOjU3ODkwfSx7ImNvbnN0Ijo2MjI1OX0seyJjb25zdCI6NjY2Mjh9LHsiY29uc3QiOjcwOTk3fV0sInR5cGUiOiJhcnJheSJ9LCJpbml0aWFsX2JvbWJlcl90aWNrIjp7ImNvbnN0IjoxNDQwfSwiaW5pdGlhbF9oZWxpY29wdGVyX3RpY2siOnsiY29uc3QiOjEyMH0sInVuY29udHJvbGxlZF9mYWxsX3FfcGVyX3RpY2siOnsiY29uc3QiOjEyMDE0OX19LCJyZXF1aXJlZCI6WyJpbml0aWFsX2hlbGljb3B0ZXJfdGljayIsImluaXRpYWxfYm9tYmVyX3RpY2siLCJkZW5pZWRfYWlyY3JhZnRfcmV0cnlfdGlja3MiLCJoZWxpY29wdGVyX2ludGVydmFsX3RpY2tzIiwiYm9tYmVyX2ludGVydmFsX3RpY2tzIiwiaGVsaWNvcHRlcl9zcGVlZF9xX3Blcl90aWNrIiwiYm9tYmVyX3NwZWVkX3FfcGVyX3RpY2siLCJoZWxpY29wdGVyX2xhbmVzX3lfcSIsImhlbGljb3B0ZXJfZHJvcF94X3B4IiwiaGVsaWNvcHRlcl9kcm9wX251bWVyYXRvciIsImhlbGljb3B0ZXJfZHJvcF9kZW5vbWluYXRvciIsImhlbGljb3B0ZXJfc3Bhd25feF9sdHJfcSIsImhlbGljb3B0ZXJfc3Bhd25feF9ydGxfcSIsImJvbWJlcl9zcGF3bl94X2x0cl9xIiwiYm9tYmVyX3NwYXduX3hfcnRsX3EiLCJib21iZXJfeV9xIiwiYm9tYmVyX2NvcnJpZG9yX3hfcSIsImJvZHlfZnJlZV9mYWxsX3FfcGVyX3RpY2siLCJjYW5vcHlfZGVzY2VudF9xX3Blcl90aWNrIiwidW5jb250cm9sbGVkX2ZhbGxfcV9wZXJfdGljayIsImNhbm9weV9vcGVuX3lfcSIsImJvbWJfYWNjZWxfcV9wZXJfdGljazIiXSwidHlwZSI6Im9iamVjdCJ9LCJ0ZXJtaW5hbCI6eyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsic2lkZV90aHJlc2hvbGQiOnsiY29uc3QiOjZ9fSwicmVxdWlyZWQiOlsic2lkZV90aHJlc2hvbGQiXSwidHlwZSI6Im9iamVjdCJ9LCJ0aW1pbmciOnsiYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7ImZyYW1lX2NsYW1wX25zIjp7ImNvbnN0IjoyNTAwMDAwMDB9LCJyZW5kZXJfZnBzX2NhcCI6eyJjb25zdCI6NjB9LCJ0aWNrX2h6Ijp7ImNvbnN0IjoxMjB9fSwicmVxdWlyZWQiOlsidGlja19oeiIsInJlbmRlcl9mcHNfY2FwIiwiZnJhbWVfY2xhbXBfbnMiXSwidHlwZSI6Im9iamVjdCJ9LCJ2aWV3cG9ydCI6eyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiaGVpZ2h0X3B4Ijp7ImNvbnN0Ijo2MDB9LCJyZXNpemFibGUiOnsiY29uc3QiOmZhbHNlfSwid2lkdGhfcHgiOnsiY29uc3QiOjgwMH19LCJyZXF1aXJlZCI6WyJ3aWR0aF9weCIsImhlaWdodF9weCIsInJlc2l6YWJsZSJdLCJ0eXBlIjoib2JqZWN0In19LCJyZXF1aXJlZCI6WyJjYW5ub24iLCJkaWZmaWN1bHR5IiwiZW50aXR5X2NhcHMiLCJnZW9tZXRyeSIsInByb2plY3RpbGUiLCJybmciLCJzY2hlbWFfdmVyc2lvbiIsInNwYXduIiwidGVybWluYWwiLCJ0aW1pbmciLCJ2aWV3cG9ydCJdLCJ0eXBlIjoib2JqZWN0In0K
```

### events-v1.json — 25063 bytes — `c88f5d2d6ed387ad21ae22afd4a22c1c932cd749df0eefdfb30d8b8f72f86fb3`

```base64
eyIkaWQiOiJ1cm46b3BlcmF0aW9uLXNreXNoaWVsZDpzY2hlbWE6ZXZlbnRzLXYxIiwiJHNjaGVtYSI6Imh0dHBzOi8vanNvbi1zY2hlbWEub3JnL2RyYWZ0LzIwMjAtMTIvc2NoZW1hIiwib25lT2YiOlt7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJlbnRpdHlfc2VxIjp7InR5cGUiOiJudWxsIn0sIm9yZGluYWwiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwicGF5bG9hZCI6eyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiY2F1c2UiOnsiYW55T2YiOlt7ImVudW0iOlsiQk9NQiIsIkxFRlRfT1ZFUlJVTiIsIlJJR0hUX09WRVJSVU4iXX0seyJ0eXBlIjoibnVsbCJ9XX0sImZyb20iOnsiZW51bSI6WyJTVEFSVCIsIlBMQVlJTkciLCJHQU1FX09WRVIiLCJFWElUIl19LCJzZXNzaW9uX2luZGV4Ijp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInRvIjp7ImVudW0iOlsiU1RBUlQiLCJQTEFZSU5HIiwiR0FNRV9PVkVSIiwiRVhJVCJdfX0sInJlcXVpcmVkIjpbImNhdXNlIiwiZnJvbSIsInRvIiwic2Vzc2lvbl9pbmRleCJdLCJ0eXBlIjoib2JqZWN0In0sInBoYXNlIjp7ImVudW0iOlswLDldfSwidGFyZ2V0X3NlcSI6eyJ0eXBlIjoibnVsbCJ9LCJ0aWNrIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi0xLCJ0eXBlIjoiaW50ZWdlciJ9LCJ0eXBlIjp7ImNvbnN0Ijoic3RhdGVfdHJhbnNpdGlvbiJ9LCJ2Ijp7ImNvbnN0IjoxfX0sInJlcXVpcmVkIjpbInYiLCJ0aWNrIiwicGhhc2UiLCJvcmRpbmFsIiwidHlwZSIsImVudGl0eV9zZXEiLCJ0YXJnZXRfc2VxIiwicGF5bG9hZCJdLCJ0eXBlIjoib2JqZWN0In0seyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiZW50aXR5X3NlcSI6eyJ0eXBlIjoibnVsbCJ9LCJvcmRpbmFsIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInBheWxvYWQiOnsiYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7ImtleSI6eyJlbnVtIjpbIkxFRlQiLCJSSUdIVCIsIkZJUkUiXX0sInByZXNzZWQiOnsidHlwZSI6ImJvb2xlYW4ifSwic2Vzc2lvbl9pbmRleCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9fSwicmVxdWlyZWQiOlsia2V5IiwicHJlc3NlZCIsInNlc3Npb25faW5kZXgiXSwidHlwZSI6Im9iamVjdCJ9LCJwaGFzZSI6eyJlbnVtIjpbMV19LCJ0YXJnZXRfc2VxIjp7InR5cGUiOiJudWxsIn0sInRpY2siOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTEsInR5cGUiOiJpbnRlZ2VyIn0sInR5cGUiOnsiY29uc3QiOiJpbnB1dF9jaGFuZ2VkIn0sInYiOnsiY29uc3QiOjF9fSwicmVxdWlyZWQiOlsidiIsInRpY2siLCJwaGFzZSIsIm9yZGluYWwiLCJ0eXBlIiwiZW50aXR5X3NlcSIsInRhcmdldF9zZXEiLCJwYXlsb2FkIl0sInR5cGUiOiJvYmplY3QifSx7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJlbnRpdHlfc2VxIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sIm9yZGluYWwiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwicGF5bG9hZCI6eyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsicG9zIjp7Iml0ZW1zIjpmYWxzZSwibWF4SXRlbXMiOjIsIm1pbkl0ZW1zIjoyLCJwcmVmaXhJdGVtcyI6W3sibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn0seyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotOTIyMzM3MjAzNjg1NDc3NTgwOCwidHlwZSI6ImludGVnZXIifV0sInR5cGUiOiJhcnJheSJ9LCJzZXNzaW9uX2luZGV4Ijp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInZlbCI6eyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjoyLCJtaW5JdGVtcyI6MiwicHJlZml4SXRlbXMiOlt7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9LHsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn1dLCJ0eXBlIjoiYXJyYXkifX0sInJlcXVpcmVkIjpbInBvcyIsInZlbCIsInNlc3Npb25faW5kZXgiXSwidHlwZSI6Im9iamVjdCJ9LCJwaGFzZSI6eyJlbnVtIjpbMV19LCJ0YXJnZXRfc2VxIjp7InR5cGUiOiJudWxsIn0sInRpY2siOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTEsInR5cGUiOiJpbnRlZ2VyIn0sInR5cGUiOnsiY29uc3QiOiJwcm9qZWN0aWxlX3NwYXduZWQifSwidiI6eyJjb25zdCI6MX19LCJyZXF1aXJlZCI6WyJ2IiwidGljayIsInBoYXNlIiwib3JkaW5hbCIsInR5cGUiLCJlbnRpdHlfc2VxIiwidGFyZ2V0X3NlcSIsInBheWxvYWQiXSwidHlwZSI6Im9iamVjdCJ9LHsiYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7ImVudGl0eV9zZXEiOnsidHlwZSI6Im51bGwifSwib3JkaW5hbCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJwYXlsb2FkIjp7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJmcm9tIjp7Im1heGltdW0iOjUsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInNlc3Npb25faW5kZXgiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwidG8iOnsibWF4aW11bSI6NSwibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifX0sInJlcXVpcmVkIjpbImZyb20iLCJ0byIsInNlc3Npb25faW5kZXgiXSwidHlwZSI6Im9iamVjdCJ9LCJwaGFzZSI6eyJlbnVtIjpbMl19LCJ0YXJnZXRfc2VxIjp7InR5cGUiOiJudWxsIn0sInRpY2siOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTEsInR5cGUiOiJpbnRlZ2VyIn0sInR5cGUiOnsiY29uc3QiOiJkaWZmaWN1bHR5X2NoYW5nZWQifSwidiI6eyJjb25zdCI6MX19LCJyZXF1aXJlZCI6WyJ2IiwidGljayIsInBoYXNlIiwib3JkaW5hbCIsInR5cGUiLCJlbnRpdHlfc2VxIiwidGFyZ2V0X3NlcSIsInBheWxvYWQiXSwidHlwZSI6Im9iamVjdCJ9LHsiYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7ImVudGl0eV9zZXEiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwib3JkaW5hbCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJwYXlsb2FkIjp7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJkaXJlY3Rpb24iOnsiZW51bSI6WyJMRUZUX1RPX1JJR0hUIiwiUklHSFRfVE9fTEVGVCJdfSwia2luZCI6eyJlbnVtIjpbIkhFTElDT1BURVIiLCJCT01CRVIiXX0sInBvcyI6eyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjoyLCJtaW5JdGVtcyI6MiwicHJlZml4SXRlbXMiOlt7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9LHsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn1dLCJ0eXBlIjoiYXJyYXkifSwic2Vzc2lvbl9pbmRleCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJ2ZWwiOnsiaXRlbXMiOmZhbHNlLCJtYXhJdGVtcyI6MiwibWluSXRlbXMiOjIsInByZWZpeEl0ZW1zIjpbeyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotOTIyMzM3MjAzNjg1NDc3NTgwOCwidHlwZSI6ImludGVnZXIifSx7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9XSwidHlwZSI6ImFycmF5In19LCJyZXF1aXJlZCI6WyJkaXJlY3Rpb24iLCJraW5kIiwicG9zIiwidmVsIiwic2Vzc2lvbl9pbmRleCJdLCJ0eXBlIjoib2JqZWN0In0sInBoYXNlIjp7ImVudW0iOlszXX0sInRhcmdldF9zZXEiOnsidHlwZSI6Im51bGwifSwidGljayI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotMSwidHlwZSI6ImludGVnZXIifSwidHlwZSI6eyJjb25zdCI6ImFpcmNyYWZ0X3NwYXduZWQifSwidiI6eyJjb25zdCI6MX19LCJyZXF1aXJlZCI6WyJ2IiwidGljayIsInBoYXNlIiwib3JkaW5hbCIsInR5cGUiLCJlbnRpdHlfc2VxIiwidGFyZ2V0X3NlcSIsInBheWxvYWQiXSwidHlwZSI6Im9iamVjdCJ9LHsiYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7ImVudGl0eV9zZXEiOnsidHlwZSI6Im51bGwifSwib3JkaW5hbCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJwYXlsb2FkIjp7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJraW5kIjp7ImVudW0iOlsiUFJPSkVDVElMRSIsIkhFTElDT1BURVIiLCJCT01CRVIiXX0sInJlYXNvbiI6eyJlbnVtIjpbIkdMT0JBTF9DQVAiLCJTVUJUWVBFX0NBUCJdfSwicmV0cnlfdGljayI6eyJhbnlPZiI6W3sibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSx7InR5cGUiOiJudWxsIn1dfSwic2Vzc2lvbl9pbmRleCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9fSwicmVxdWlyZWQiOlsia2luZCIsInJlYXNvbiIsInJldHJ5X3RpY2siLCJzZXNzaW9uX2luZGV4Il0sInR5cGUiOiJvYmplY3QifSwicGhhc2UiOnsiZW51bSI6WzEsM119LCJ0YXJnZXRfc2VxIjp7InR5cGUiOiJudWxsIn0sInRpY2siOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTEsInR5cGUiOiJpbnRlZ2VyIn0sInR5cGUiOnsiY29uc3QiOiJzcGF3bl9kZW5pZWQifSwidiI6eyJjb25zdCI6MX19LCJyZXF1aXJlZCI6WyJ2IiwidGljayIsInBoYXNlIiwib3JkaW5hbCIsInR5cGUiLCJlbnRpdHlfc2VxIiwidGFyZ2V0X3NlcSIsInBheWxvYWQiXSwidHlwZSI6Im9iamVjdCJ9LHsiYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7ImVudGl0eV9zZXEiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwib3JkaW5hbCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJwYXlsb2FkIjp7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJraW5kIjp7ImVudW0iOlsiUEFSQUNIVVRJU1QiLCJCT01CIl19LCJwb3MiOnsiaXRlbXMiOmZhbHNlLCJtYXhJdGVtcyI6MiwibWluSXRlbXMiOjIsInByZWZpeEl0ZW1zIjpbeyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotOTIyMzM3MjAzNjg1NDc3NTgwOCwidHlwZSI6ImludGVnZXIifSx7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9XSwidHlwZSI6ImFycmF5In0sInNlc3Npb25faW5kZXgiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwidmVsIjp7Iml0ZW1zIjpmYWxzZSwibWF4SXRlbXMiOjIsIm1pbkl0ZW1zIjoyLCJwcmVmaXhJdGVtcyI6W3sibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn0seyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotOTIyMzM3MjAzNjg1NDc3NTgwOCwidHlwZSI6ImludGVnZXIifV0sInR5cGUiOiJhcnJheSJ9fSwicmVxdWlyZWQiOlsia2luZCIsInBvcyIsInZlbCIsInNlc3Npb25faW5kZXgiXSwidHlwZSI6Im9iamVjdCJ9LCJwaGFzZSI6eyJlbnVtIjpbM119LCJ0YXJnZXRfc2VxIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInRpY2siOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTEsInR5cGUiOiJpbnRlZ2VyIn0sInR5cGUiOnsiY29uc3QiOiJjaGlsZF9zcGF3bmVkIn0sInYiOnsiY29uc3QiOjF9fSwicmVxdWlyZWQiOlsidiIsInRpY2siLCJwaGFzZSIsIm9yZGluYWwiLCJ0eXBlIiwiZW50aXR5X3NlcSIsInRhcmdldF9zZXEiLCJwYXlsb2FkIl0sInR5cGUiOiJvYmplY3QifSx7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJlbnRpdHlfc2VxIjp7InR5cGUiOiJudWxsIn0sIm9yZGluYWwiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwicGF5bG9hZCI6eyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiYXR0ZW1wdF90aWNrIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sImNoaWxkX3R5cGUiOnsiZW51bSI6WyJwYXJhY2h1dGlzdCIsImJvbWIiXX0sInBhcmVudF9zZXEiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwicmVhc29uIjp7ImVudW0iOlsiZ2xvYmFsX2NhcCIsInN1YnR5cGVfY2FwIl19LCJzZXNzaW9uX2luZGV4Ijp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn19LCJyZXF1aXJlZCI6WyJhdHRlbXB0X3RpY2siLCJjaGlsZF90eXBlIiwicGFyZW50X3NlcSIsInJlYXNvbiIsInNlc3Npb25faW5kZXgiXSwidHlwZSI6Im9iamVjdCJ9LCJwaGFzZSI6eyJlbnVtIjpbM119LCJ0YXJnZXRfc2VxIjp7InR5cGUiOiJudWxsIn0sInRpY2siOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTEsInR5cGUiOiJpbnRlZ2VyIn0sInR5cGUiOnsiY29uc3QiOiJjaGlsZF9yZWxlYXNlX2RlbmllZCJ9LCJ2Ijp7ImNvbnN0IjoxfX0sInJlcXVpcmVkIjpbInYiLCJ0aWNrIiwicGhhc2UiLCJvcmRpbmFsIiwidHlwZSIsImVudGl0eV9zZXEiLCJ0YXJnZXRfc2VxIiwicGF5bG9hZCJdLCJ0eXBlIjoib2JqZWN0In0seyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiZW50aXR5X3NlcSI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJvcmRpbmFsIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInBheWxvYWQiOnsiYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7ImF0dGVtcHRfdGljayI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJjaGlsZF90eXBlIjp7ImVudW0iOlsiUEFSQUNIVVRJU1QiLCJCT01CIl19LCJzZXNzaW9uX2luZGV4Ijp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInRyaWdnZXJfcG9zIjp7Iml0ZW1zIjpmYWxzZSwibWF4SXRlbXMiOjIsIm1pbkl0ZW1zIjoyLCJwcmVmaXhJdGVtcyI6W3sibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn0seyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotOTIyMzM3MjAzNjg1NDc3NTgwOCwidHlwZSI6ImludGVnZXIifV0sInR5cGUiOiJhcnJheSJ9fSwicmVxdWlyZWQiOlsiYXR0ZW1wdF90aWNrIiwiY2hpbGRfdHlwZSIsInRyaWdnZXJfcG9zIiwic2Vzc2lvbl9pbmRleCJdLCJ0eXBlIjoib2JqZWN0In0sInBoYXNlIjp7ImVudW0iOls0XX0sInRhcmdldF9zZXEiOnsidHlwZSI6Im51bGwifSwidGljayI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotMSwidHlwZSI6ImludGVnZXIifSwidHlwZSI6eyJjb25zdCI6InJlbGVhc2VfdHJpZ2dlcmVkIn0sInYiOnsiY29uc3QiOjF9fSwicmVxdWlyZWQiOlsidiIsInRpY2siLCJwaGFzZSIsIm9yZGluYWwiLCJ0eXBlIiwiZW50aXR5X3NlcSIsInRhcmdldF9zZXEiLCJwYXlsb2FkIl0sInR5cGUiOiJvYmplY3QifSx7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJlbnRpdHlfc2VxIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sIm9yZGluYWwiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwicGF5bG9hZCI6eyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiZnJvbSI6eyJlbnVtIjpbIkZSRUVfRkFMTCIsIkNBTk9QWV9ERVNDRU5UIiwiVU5DT05UUk9MTEVEX0ZBTEwiXX0sInJlYXNvbiI6eyJjb25zdCI6IkNBTk9QWV9PUEVOIn0sInNlc3Npb25faW5kZXgiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwidG8iOnsiZW51bSI6WyJGUkVFX0ZBTEwiLCJDQU5PUFlfREVTQ0VOVCIsIlVOQ09OVFJPTExFRF9GQUxMIl19fSwicmVxdWlyZWQiOlsiZnJvbSIsInJlYXNvbiIsInRvIiwic2Vzc2lvbl9pbmRleCJdLCJ0eXBlIjoib2JqZWN0In0sInBoYXNlIjp7ImVudW0iOls0XX0sInRhcmdldF9zZXEiOnsidHlwZSI6Im51bGwifSwidGljayI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotMSwidHlwZSI6ImludGVnZXIifSwidHlwZSI6eyJjb25zdCI6ImJvZHlfc3RhdGVfY2hhbmdlZCJ9LCJ2Ijp7ImNvbnN0IjoxfX0sInJlcXVpcmVkIjpbInYiLCJ0aWNrIiwicGhhc2UiLCJvcmRpbmFsIiwidHlwZSIsImVudGl0eV9zZXEiLCJ0YXJnZXRfc2VxIiwicGF5bG9hZCJdLCJ0eXBlIjoib2JqZWN0In0seyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiZW50aXR5X3NlcSI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJvcmRpbmFsIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInBheWxvYWQiOnsiYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7ImZyb20iOnsiZW51bSI6WyJGUkVFX0ZBTEwiLCJDQU5PUFlfREVTQ0VOVCIsIlVOQ09OVFJPTExFRF9GQUxMIl19LCJyZWFzb24iOnsiY29uc3QiOiJDQU5PUFlfSElUIn0sInNlc3Npb25faW5kZXgiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwidG8iOnsiZW51bSI6WyJGUkVFX0ZBTEwiLCJDQU5PUFlfREVTQ0VOVCIsIlVOQ09OVFJPTExFRF9GQUxMIl19fSwicmVxdWlyZWQiOlsiZnJvbSIsInJlYXNvbiIsInRvIiwic2Vzc2lvbl9pbmRleCJdLCJ0eXBlIjoib2JqZWN0In0sInBoYXNlIjp7ImVudW0iOls1XX0sInRhcmdldF9zZXEiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwidGljayI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotMSwidHlwZSI6ImludGVnZXIifSwidHlwZSI6eyJjb25zdCI6ImJvZHlfc3RhdGVfY2hhbmdlZCJ9LCJ2Ijp7ImNvbnN0IjoxfX0sInJlcXVpcmVkIjpbInYiLCJ0aWNrIiwicGhhc2UiLCJvcmRpbmFsIiwidHlwZSIsImVudGl0eV9zZXEiLCJ0YXJnZXRfc2VxIiwicGF5bG9hZCJdLCJ0eXBlIjoib2JqZWN0In0seyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiZW50aXR5X3NlcSI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJvcmRpbmFsIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInBheWxvYWQiOnsiYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7InNjb3JlX2RlbHRhIjp7InR5cGUiOiJpbnRlZ2VyIn0sInNlc3Npb25faW5kZXgiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwidGFyZ2V0X2NvbXBvbmVudCI6eyJlbnVtIjpbIkJPTUIiLCJDQU5PUFkiLCJCT0RZIiwiSEVMSUNPUFRFUiIsIkJPTUJFUiJdfX0sInJlcXVpcmVkIjpbInNjb3JlX2RlbHRhIiwidGFyZ2V0X2NvbXBvbmVudCIsInNlc3Npb25faW5kZXgiXSwidHlwZSI6Im9iamVjdCJ9LCJwaGFzZSI6eyJlbnVtIjpbNV19LCJ0YXJnZXRfc2VxIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInRpY2siOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTEsInR5cGUiOiJpbnRlZ2VyIn0sInR5cGUiOnsiY29uc3QiOiJoaXRfcmVzb2x2ZWQifSwidiI6eyJjb25zdCI6MX19LCJyZXF1aXJlZCI6WyJ2IiwidGljayIsInBoYXNlIiwib3JkaW5hbCIsInR5cGUiLCJlbnRpdHlfc2VxIiwidGFyZ2V0X3NlcSIsInBheWxvYWQiXSwidHlwZSI6Im9iamVjdCJ9LHsiYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7ImVudGl0eV9zZXEiOnsidHlwZSI6Im51bGwifSwib3JkaW5hbCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJwYXlsb2FkIjp7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJkZWx0YSI6eyJ0eXBlIjoiaW50ZWdlciJ9LCJmcm9tIjp7InR5cGUiOiJpbnRlZ2VyIn0sInNlc3Npb25faW5kZXgiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwidG8iOnsidHlwZSI6ImludGVnZXIifX0sInJlcXVpcmVkIjpbImRlbHRhIiwiZnJvbSIsInRvIiwic2Vzc2lvbl9pbmRleCJdLCJ0eXBlIjoib2JqZWN0In0sInBoYXNlIjp7ImVudW0iOls1XX0sInRhcmdldF9zZXEiOnsidHlwZSI6Im51bGwifSwidGljayI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotMSwidHlwZSI6ImludGVnZXIifSwidHlwZSI6eyJjb25zdCI6InNjb3JlX2NoYW5nZWQifSwidiI6eyJjb25zdCI6MX19LCJyZXF1aXJlZCI6WyJ2IiwidGljayIsInBoYXNlIiwib3JkaW5hbCIsInR5cGUiLCJlbnRpdHlfc2VxIiwidGFyZ2V0X3NlcSIsInBheWxvYWQiXSwidHlwZSI6Im9iamVjdCJ9LHsiYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7ImVudGl0eV9zZXEiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwib3JkaW5hbCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJwYXlsb2FkIjp7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJzZXNzaW9uX2luZGV4Ijp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn19LCJyZXF1aXJlZCI6WyJzZXNzaW9uX2luZGV4Il0sInR5cGUiOiJvYmplY3QifSwicGhhc2UiOnsiZW51bSI6WzZdfSwidGFyZ2V0X3NlcSI6eyJ0eXBlIjoibnVsbCJ9LCJ0aWNrIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi0xLCJ0eXBlIjoiaW50ZWdlciJ9LCJ0eXBlIjp7ImNvbnN0IjoiY2Fubm9uX2hpdCJ9LCJ2Ijp7ImNvbnN0IjoxfX0sInJlcXVpcmVkIjpbInYiLCJ0aWNrIiwicGhhc2UiLCJvcmRpbmFsIiwidHlwZSIsImVudGl0eV9zZXEiLCJ0YXJnZXRfc2VxIiwicGF5bG9hZCJdLCJ0eXBlIjoib2JqZWN0In0seyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiZW50aXR5X3NlcSI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJvcmRpbmFsIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInBheWxvYWQiOnsiYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7ImZyb21fY291bnQiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwic2Vzc2lvbl9pbmRleCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJzaWRlIjp7ImVudW0iOlsiTEVGVCIsIlJJR0hUIl19LCJ0b19jb3VudCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9fSwicmVxdWlyZWQiOlsiZnJvbV9jb3VudCIsInNpZGUiLCJ0b19jb3VudCIsInNlc3Npb25faW5kZXgiXSwidHlwZSI6Im9iamVjdCJ9LCJwaGFzZSI6eyJlbnVtIjpbN119LCJ0YXJnZXRfc2VxIjp7InR5cGUiOiJudWxsIn0sInRpY2siOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTEsInR5cGUiOiJpbnRlZ2VyIn0sInR5cGUiOnsiY29uc3QiOiJsYW5kaW5nIn0sInYiOnsiY29uc3QiOjF9fSwicmVxdWlyZWQiOlsidiIsInRpY2siLCJwaGFzZSIsIm9yZGluYWwiLCJ0eXBlIiwiZW50aXR5X3NlcSIsInRhcmdldF9zZXEiLCJwYXlsb2FkIl0sInR5cGUiOiJvYmplY3QifSx7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJlbnRpdHlfc2VxIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sIm9yZGluYWwiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwicGF5bG9hZCI6eyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsia2luZCI6eyJlbnVtIjpbIlBBUkFDSFVUSVNUIiwiQk9NQiJdfSwic2Vzc2lvbl9pbmRleCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJzdGF0ZSI6eyJhbnlPZiI6W3siZW51bSI6WyJGUkVFX0ZBTEwiLCJDQU5PUFlfREVTQ0VOVCIsIlVOQ09OVFJPTExFRF9GQUxMIl19LHsidHlwZSI6Im51bGwifV19fSwicmVxdWlyZWQiOlsia2luZCIsInN0YXRlIiwic2Vzc2lvbl9pbmRleCJdLCJ0eXBlIjoib2JqZWN0In0sInBoYXNlIjp7ImVudW0iOls3XX0sInRhcmdldF9zZXEiOnsidHlwZSI6Im51bGwifSwidGljayI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotMSwidHlwZSI6ImludGVnZXIifSwidHlwZSI6eyJjb25zdCI6Imdyb3VuZF9pbXBhY3QifSwidiI6eyJjb25zdCI6MX19LCJyZXF1aXJlZCI6WyJ2IiwidGljayIsInBoYXNlIiwib3JkaW5hbCIsInR5cGUiLCJlbnRpdHlfc2VxIiwidGFyZ2V0X3NlcSIsInBheWxvYWQiXSwidHlwZSI6Im9iamVjdCJ9LHsiYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7ImVudGl0eV9zZXEiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwib3JkaW5hbCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJwYXlsb2FkIjp7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJraW5kIjp7ImVudW0iOlsiUFJPSkVDVElMRSIsIkhFTElDT1BURVIiLCJQQVJBQ0hVVElTVCIsIkJPTUJFUiIsIkJPTUIiXX0sInJlYXNvbiI6eyJlbnVtIjpbIkJPVU5EUyIsIkxJRkVUSU1FIl19LCJzZXNzaW9uX2luZGV4Ijp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn19LCJyZXF1aXJlZCI6WyJraW5kIiwicmVhc29uIiwic2Vzc2lvbl9pbmRleCJdLCJ0eXBlIjoib2JqZWN0In0sInBoYXNlIjp7ImVudW0iOls4XX0sInRhcmdldF9zZXEiOnsidHlwZSI6Im51bGwifSwidGljayI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotMSwidHlwZSI6ImludGVnZXIifSwidHlwZSI6eyJjb25zdCI6ImVudGl0eV9jdWxsZWQifSwidiI6eyJjb25zdCI6MX19LCJyZXF1aXJlZCI6WyJ2IiwidGljayIsInBoYXNlIiwib3JkaW5hbCIsInR5cGUiLCJlbnRpdHlfc2VxIiwidGFyZ2V0X3NlcSIsInBheWxvYWQiXSwidHlwZSI6Im9iamVjdCJ9LHsiYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7ImVudGl0eV9zZXEiOnsidHlwZSI6Im51bGwifSwib3JkaW5hbCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJwYXlsb2FkIjp7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJjYXVzZSI6eyJlbnVtIjpbIkJPTUIiLCJMRUZUX09WRVJSVU4iLCJSSUdIVF9PVkVSUlVOIl19LCJsZWZ0X2NvdW50Ijp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInJpZ2h0X2NvdW50Ijp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInNlc3Npb25faW5kZXgiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifX0sInJlcXVpcmVkIjpbImNhdXNlIiwibGVmdF9jb3VudCIsInJpZ2h0X2NvdW50Iiwic2Vzc2lvbl9pbmRleCJdLCJ0eXBlIjoib2JqZWN0In0sInBoYXNlIjp7ImVudW0iOls5XX0sInRhcmdldF9zZXEiOnsidHlwZSI6Im51bGwifSwidGljayI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotMSwidHlwZSI6ImludGVnZXIifSwidHlwZSI6eyJjb25zdCI6InRlcm1pbmFsX3NlbGVjdGVkIn0sInYiOnsiY29uc3QiOjF9fSwicmVxdWlyZWQiOlsidiIsInRpY2siLCJwaGFzZSIsIm9yZGluYWwiLCJ0eXBlIiwiZW50aXR5X3NlcSIsInRhcmdldF9zZXEiLCJwYXlsb2FkIl0sInR5cGUiOiJvYmplY3QifSx7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJlbnRpdHlfc2VxIjp7InR5cGUiOiJudWxsIn0sIm9yZGluYWwiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwicGF5bG9hZCI6eyIkaWQiOiJ1cm46b3BlcmF0aW9uLXNreXNoaWVsZDpzY2hlbWE6c25hcHNob3QtdjEiLCIkc2NoZW1hIjoiaHR0cHM6Ly9qc29uLXNjaGVtYS5vcmcvZHJhZnQvMjAyMC0xMi9zY2hlbWEiLCJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiYXBwX3N0YXRlIjp7ImVudW0iOlsiU1RBUlQiLCJQTEFZSU5HIiwiR0FNRV9PVkVSIiwiRVhJVCJdfSwiY2Fubm9uX2FuZ2xlX2RlZyI6eyJtYXhpbXVtIjotMTUsIm1pbmltdW0iOi0xNjUsInR5cGUiOiJpbnRlZ2VyIn0sImRlbmlhbF9jb3VudGVycyI6eyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiYm9tYl9zdWJ0eXBlX2RlbmllZCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJib21iZXJfc3VidHlwZV9kZW5pZWQiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwiZ2xvYmFsX2NhcF9kZW5pZWQiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwiaGVsaWNvcHRlcl9zdWJ0eXBlX2RlbmllZCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJwYXJhY2h1dGlzdF9zdWJ0eXBlX2RlbmllZCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJwcm9qZWN0aWxlX3N1YnR5cGVfZGVuaWVkIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn19LCJyZXF1aXJlZCI6WyJib21iX3N1YnR5cGVfZGVuaWVkIiwiYm9tYmVyX3N1YnR5cGVfZGVuaWVkIiwiZ2xvYmFsX2NhcF9kZW5pZWQiLCJoZWxpY29wdGVyX3N1YnR5cGVfZGVuaWVkIiwicGFyYWNodXRpc3Rfc3VidHlwZV9kZW5pZWQiLCJwcm9qZWN0aWxlX3N1YnR5cGVfZGVuaWVkIl0sInR5cGUiOiJvYmplY3QifSwiZGlmZmljdWx0eSI6eyJtYXhpbXVtIjo1LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJlbnRpdGllcyI6eyJpdGVtcyI6eyJvbmVPZiI6W3siYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7ImFnZV90aWNrcyI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJraW5kIjp7ImNvbnN0IjoiUFJPSkVDVElMRSJ9LCJwb3MiOnsiaXRlbXMiOmZhbHNlLCJtYXhJdGVtcyI6MiwibWluSXRlbXMiOjIsInByZWZpeEl0ZW1zIjpbeyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotOTIyMzM3MjAzNjg1NDc3NTgwOCwidHlwZSI6ImludGVnZXIifSx7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9XSwidHlwZSI6ImFycmF5In0sInNlcSI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJ2ZWwiOnsiaXRlbXMiOmZhbHNlLCJtYXhJdGVtcyI6MiwibWluSXRlbXMiOjIsInByZWZpeEl0ZW1zIjpbeyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotOTIyMzM3MjAzNjg1NDc3NTgwOCwidHlwZSI6ImludGVnZXIifSx7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9XSwidHlwZSI6ImFycmF5In19LCJyZXF1aXJlZCI6WyJhZ2VfdGlja3MiLCJraW5kIiwicG9zIiwic2VxIiwidmVsIl0sInR5cGUiOiJvYmplY3QifSx7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJhZ2VfdGlja3MiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwiZGlyZWN0aW9uIjp7ImVudW0iOlsiTEVGVF9UT19SSUdIVCIsIlJJR0hUX1RPX0xFRlQiXX0sImtpbmQiOnsiY29uc3QiOiJIRUxJQ09QVEVSIn0sImxhbmVfeV9xIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9LCJwb3MiOnsiaXRlbXMiOmZhbHNlLCJtYXhJdGVtcyI6MiwibWluSXRlbXMiOjIsInByZWZpeEl0ZW1zIjpbeyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotOTIyMzM3MjAzNjg1NDc3NTgwOCwidHlwZSI6ImludGVnZXIifSx7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9XSwidHlwZSI6ImFycmF5In0sInJlbGVhc2Vfc3RhdHVzIjp7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJhdHRlbXB0X3RpY2siOnsiYW55T2YiOlt7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0seyJ0eXBlIjoibnVsbCJ9XX0sImNoaWxkX2tpbmQiOnsiYW55T2YiOlt7ImVudW0iOlsiUEFSQUNIVVRJU1QiLCJCT01CIl19LHsidHlwZSI6Im51bGwifV19LCJvdXRjb21lIjp7ImFueU9mIjpbeyJlbnVtIjpbIkFETUlUVEVEIiwiR0xPQkFMX0NBUCIsIlNVQlRZUEVfQ0FQIl19LHsidHlwZSI6Im51bGwifV19LCJzdGF0dXMiOnsiZW51bSI6WyJOT05FIiwiQVJNRUQiLCJUUklHR0VSRUQiLCJTUEVOVCJdfSwidHJpZ2dlcl94X3EiOnsiYW55T2YiOlt7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9LHsidHlwZSI6Im51bGwifV19LCJ0cmlnZ2VyX3lfcSI6eyJhbnlPZiI6W3sibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn0seyJ0eXBlIjoibnVsbCJ9XX19LCJyZXF1aXJlZCI6WyJhdHRlbXB0X3RpY2siLCJjaGlsZF9raW5kIiwib3V0Y29tZSIsInN0YXR1cyIsInRyaWdnZXJfeF9xIiwidHJpZ2dlcl95X3EiXSwidHlwZSI6Im9iamVjdCJ9LCJzZXEiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwidmVsIjp7Iml0ZW1zIjpmYWxzZSwibWF4SXRlbXMiOjIsIm1pbkl0ZW1zIjoyLCJwcmVmaXhJdGVtcyI6W3sibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn0seyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotOTIyMzM3MjAzNjg1NDc3NTgwOCwidHlwZSI6ImludGVnZXIifV0sInR5cGUiOiJhcnJheSJ9fSwicmVxdWlyZWQiOlsiYWdlX3RpY2tzIiwia2luZCIsInBvcyIsInNlcSIsInZlbCIsImRpcmVjdGlvbiIsImxhbmVfeV9xIiwicmVsZWFzZV9zdGF0dXMiXSwidHlwZSI6Im9iamVjdCJ9LHsiYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7ImFnZV90aWNrcyI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJib2R5X3N0YXRlIjp7ImVudW0iOlsiRlJFRV9GQUxMIiwiQ0FOT1BZX0RFU0NFTlQiLCJVTkNPTlRST0xMRURfRkFMTCJdfSwia2luZCI6eyJjb25zdCI6IlBBUkFDSFVUSVNUIn0sInBvcyI6eyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjoyLCJtaW5JdGVtcyI6MiwicHJlZml4SXRlbXMiOlt7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9LHsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn1dLCJ0eXBlIjoiYXJyYXkifSwic2VxIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInZlbCI6eyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjoyLCJtaW5JdGVtcyI6MiwicHJlZml4SXRlbXMiOlt7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9LHsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn1dLCJ0eXBlIjoiYXJyYXkifX0sInJlcXVpcmVkIjpbImFnZV90aWNrcyIsImtpbmQiLCJwb3MiLCJzZXEiLCJ2ZWwiLCJib2R5X3N0YXRlIl0sInR5cGUiOiJvYmplY3QifSx7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJhZ2VfdGlja3MiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwiZGlyZWN0aW9uIjp7ImVudW0iOlsiTEVGVF9UT19SSUdIVCIsIlJJR0hUX1RPX0xFRlQiXX0sImtpbmQiOnsiY29uc3QiOiJCT01CRVIifSwicG9zIjp7Iml0ZW1zIjpmYWxzZSwibWF4SXRlbXMiOjIsIm1pbkl0ZW1zIjoyLCJwcmVmaXhJdGVtcyI6W3sibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn0seyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotOTIyMzM3MjAzNjg1NDc3NTgwOCwidHlwZSI6ImludGVnZXIifV0sInR5cGUiOiJhcnJheSJ9LCJyZWxlYXNlX3N0YXR1cyI6eyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiYXR0ZW1wdF90aWNrIjp7ImFueU9mIjpbeyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LHsidHlwZSI6Im51bGwifV19LCJjaGlsZF9raW5kIjp7ImFueU9mIjpbeyJlbnVtIjpbIlBBUkFDSFVUSVNUIiwiQk9NQiJdfSx7InR5cGUiOiJudWxsIn1dfSwib3V0Y29tZSI6eyJhbnlPZiI6W3siZW51bSI6WyJBRE1JVFRFRCIsIkdMT0JBTF9DQVAiLCJTVUJUWVBFX0NBUCJdfSx7InR5cGUiOiJudWxsIn1dfSwic3RhdHVzIjp7ImVudW0iOlsiTk9ORSIsIkFSTUVEIiwiVFJJR0dFUkVEIiwiU1BFTlQiXX0sInRyaWdnZXJfeF9xIjp7ImFueU9mIjpbeyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotOTIyMzM3MjAzNjg1NDc3NTgwOCwidHlwZSI6ImludGVnZXIifSx7InR5cGUiOiJudWxsIn1dfSwidHJpZ2dlcl95X3EiOnsiYW55T2YiOlt7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9LHsidHlwZSI6Im51bGwifV19fSwicmVxdWlyZWQiOlsiYXR0ZW1wdF90aWNrIiwiY2hpbGRfa2luZCIsIm91dGNvbWUiLCJzdGF0dXMiLCJ0cmlnZ2VyX3hfcSIsInRyaWdnZXJfeV9xIl0sInR5cGUiOiJvYmplY3QifSwic2VxIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInZlbCI6eyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjoyLCJtaW5JdGVtcyI6MiwicHJlZml4SXRlbXMiOlt7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9LHsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn1dLCJ0eXBlIjoiYXJyYXkifX0sInJlcXVpcmVkIjpbImFnZV90aWNrcyIsImtpbmQiLCJwb3MiLCJzZXEiLCJ2ZWwiLCJkaXJlY3Rpb24iLCJyZWxlYXNlX3N0YXR1cyJdLCJ0eXBlIjoib2JqZWN0In0seyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiYWdlX3RpY2tzIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sImtpbmQiOnsiY29uc3QiOiJCT01CIn0sInBvcyI6eyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjoyLCJtaW5JdGVtcyI6MiwicHJlZml4SXRlbXMiOlt7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9LHsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn1dLCJ0eXBlIjoiYXJyYXkifSwic2VxIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInZlbCI6eyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjoyLCJtaW5JdGVtcyI6MiwicHJlZml4SXRlbXMiOlt7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9LHsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn1dLCJ0eXBlIjoiYXJyYXkifX0sInJlcXVpcmVkIjpbImFnZV90aWNrcyIsImtpbmQiLCJwb3MiLCJzZXEiLCJ2ZWwiXSwidHlwZSI6Im9iamVjdCJ9XX0sInR5cGUiOiJhcnJheSJ9LCJpbnB1dF9zdGF0ZSI6eyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiZmlyZSI6eyJ0eXBlIjoiYm9vbGVhbiJ9LCJsZWZ0Ijp7InR5cGUiOiJib29sZWFuIn0sInJpZ2h0Ijp7InR5cGUiOiJib29sZWFuIn19LCJyZXF1aXJlZCI6WyJmaXJlIiwibGVmdCIsInJpZ2h0Il0sInR5cGUiOiJvYmplY3QifSwibGVmdF9jb3VudCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJuZXh0X2VudGl0eV9zZXEiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwibmV4dF9maXJlX3RpY2siOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwicGVuZGluZ19yZWxlYXNlcyI6eyJpdGVtcyI6eyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiYXR0ZW1wdF90aWNrIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sImNoaWxkX2tpbmQiOnsiZW51bSI6WyJQQVJBQ0hVVElTVCIsIkJPTUIiXX0sImNoaWxkX3ZlbF94X3EiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn0sInBhcmVudF9zZXEiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwidHJpZ2dlcl94X3EiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn0sInRyaWdnZXJfeV9xIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9fSwicmVxdWlyZWQiOlsiYXR0ZW1wdF90aWNrIiwiY2hpbGRfa2luZCIsImNoaWxkX3ZlbF94X3EiLCJwYXJlbnRfc2VxIiwidHJpZ2dlcl94X3EiLCJ0cmlnZ2VyX3lfcSJdLCJ0eXBlIjoib2JqZWN0In0sInR5cGUiOiJhcnJheSJ9LCJyaWdodF9jb3VudCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJybmdfc3RhdGUiOnsibWF4aW11bSI6MTg0NDY3NDQwNzM3MDk1NTE2MTUsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInNjb3JlIjp7InR5cGUiOiJpbnRlZ2VyIn0sInNlc3Npb25faW5kZXgiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwic3Bhd25fZGVhZGxpbmVzIjp7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJib21iZXJfdGljayI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJoZWxpY29wdGVyX3RpY2siOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifX0sInJlcXVpcmVkIjpbImJvbWJlcl90aWNrIiwiaGVsaWNvcHRlcl90aWNrIl0sInR5cGUiOiJvYmplY3QifSwidGVybWluYWxfY2F1c2UiOnsiYW55T2YiOlt7ImVudW0iOlsiQk9NQiIsIkxFRlRfT1ZFUlJVTiIsIlJJR0hUX09WRVJSVU4iXX0seyJ0eXBlIjoibnVsbCJ9XX0sInRpY2siOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTEsInR5cGUiOiJpbnRlZ2VyIn19LCJyZXF1aXJlZCI6WyJhcHBfc3RhdGUiLCJjYW5ub25fYW5nbGVfZGVnIiwiZGVuaWFsX2NvdW50ZXJzIiwiZGlmZmljdWx0eSIsImVudGl0aWVzIiwiaW5wdXRfc3RhdGUiLCJsZWZ0X2NvdW50IiwibmV4dF9lbnRpdHlfc2VxIiwibmV4dF9maXJlX3RpY2siLCJwZW5kaW5nX3JlbGVhc2VzIiwicmlnaHRfY291bnQiLCJybmdfc3RhdGUiLCJzY29yZSIsInNlc3Npb25faW5kZXgiLCJzcGF3bl9kZWFkbGluZXMiLCJ0ZXJtaW5hbF9jYXVzZSIsInRpY2siXSwidHlwZSI6Im9iamVjdCJ9LCJwaGFzZSI6eyJlbnVtIjpbMCwxMF19LCJ0YXJnZXRfc2VxIjp7InR5cGUiOiJudWxsIn0sInRpY2siOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTEsInR5cGUiOiJpbnRlZ2VyIn0sInR5cGUiOnsiY29uc3QiOiJzbmFwc2hvdCJ9LCJ2Ijp7ImNvbnN0IjoxfX0sInJlcXVpcmVkIjpbInYiLCJ0aWNrIiwicGhhc2UiLCJvcmRpbmFsIiwidHlwZSIsImVudGl0eV9zZXEiLCJ0YXJnZXRfc2VxIiwicGF5bG9hZCJdLCJ0eXBlIjoib2JqZWN0In1dLCJ0aXRsZSI6Ik9uZSBjYW5vbmljYWwgZXZlbnRzLXYxIEpTT05MIHJlY29yZCJ9Cg==
```

### fixture-manifest-v1.json — 907 bytes — `d30fda3f1aa2630784d175c63b312455c6fa5dbe70f8bdbbf9060e7266a651d3`

```base64
eyIkaWQiOiJ1cm46b3BlcmF0aW9uLXNreXNoaWVsZDpzY2hlbWE6Zml4dHVyZS1tYW5pZmVzdC12MSIsIiRzY2hlbWEiOiJodHRwczovL2pzb24tc2NoZW1hLm9yZy9kcmFmdC8yMDIwLTEyL3NjaGVtYSIsImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJmaXh0dXJlcyI6eyJpdGVtcyI6eyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiZGVyaXZhdGlvbl9tZXRob2QiOnsiZW51bSI6WyJleGFjdC1yYXRpb25hbCIsImhhbmQtZGVyaXZlZC1zdGF0ZSIsIm5vcm1hdGl2ZS1yZmMtYnl0ZXMiLCJzY2hlbWFmcmVlemUtdjEiLCJ0cmFjZS1jb25zdHJ1Y3Rpb24iLCJmYXVsdC1pbmplY3Rpb24iXX0sImluZGVwZW5kZW50X3Jldmlld2VyIjp7InBhdHRlcm4iOiJeW2EtejAtOV1bYS16MC05Ll8vLV17MCwxMjd9JCIsInR5cGUiOiJzdHJpbmcifSwicGF0aCI6eyJwYXR0ZXJuIjoiXmZpeHR1cmVzL1thLXowLTldW2EtejAtOS5fLy1dezAsMTkxfSQiLCJ0eXBlIjoic3RyaW5nIn0sInJldmlld2VkX2F0Ijp7InBhdHRlcm4iOiJeWzAtOV17NH0tWzAtOV17Mn0tWzAtOV17Mn1UWzAtOV17Mn06WzAtOV17Mn06WzAtOV17Mn1aJCIsInR5cGUiOiJzdHJpbmcifSwic2hhMjU2Ijp7InBhdHRlcm4iOiJeWzAtOWEtZl17NjR9JCIsInR5cGUiOiJzdHJpbmcifX0sInJlcXVpcmVkIjpbImRlcml2YXRpb25fbWV0aG9kIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiLCJwYXRoIiwicmV2aWV3ZWRfYXQiLCJzaGEyNTYiXSwidHlwZSI6Im9iamVjdCJ9LCJtaW5JdGVtcyI6MSwidHlwZSI6ImFycmF5In0sInNjaGVtYV92ZXJzaW9uIjp7ImNvbnN0IjoxfX0sInJlcXVpcmVkIjpbImZpeHR1cmVzIiwic2NoZW1hX3ZlcnNpb24iXSwidHlwZSI6Im9iamVjdCJ9Cg==
```

### snapshot-v1.json — 8827 bytes — `795848a402ae8044c8a7d75a4c9e74376b41af1081c22f7066e661739b36b273`

```base64
eyIkaWQiOiJ1cm46b3BlcmF0aW9uLXNreXNoaWVsZDpzY2hlbWE6c25hcHNob3QtdjEiLCIkc2NoZW1hIjoiaHR0cHM6Ly9qc29uLXNjaGVtYS5vcmcvZHJhZnQvMjAyMC0xMi9zY2hlbWEiLCJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiYXBwX3N0YXRlIjp7ImVudW0iOlsiU1RBUlQiLCJQTEFZSU5HIiwiR0FNRV9PVkVSIiwiRVhJVCJdfSwiY2Fubm9uX2FuZ2xlX2RlZyI6eyJtYXhpbXVtIjotMTUsIm1pbmltdW0iOi0xNjUsInR5cGUiOiJpbnRlZ2VyIn0sImRlbmlhbF9jb3VudGVycyI6eyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiYm9tYl9zdWJ0eXBlX2RlbmllZCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJib21iZXJfc3VidHlwZV9kZW5pZWQiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwiZ2xvYmFsX2NhcF9kZW5pZWQiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwiaGVsaWNvcHRlcl9zdWJ0eXBlX2RlbmllZCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJwYXJhY2h1dGlzdF9zdWJ0eXBlX2RlbmllZCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJwcm9qZWN0aWxlX3N1YnR5cGVfZGVuaWVkIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn19LCJyZXF1aXJlZCI6WyJib21iX3N1YnR5cGVfZGVuaWVkIiwiYm9tYmVyX3N1YnR5cGVfZGVuaWVkIiwiZ2xvYmFsX2NhcF9kZW5pZWQiLCJoZWxpY29wdGVyX3N1YnR5cGVfZGVuaWVkIiwicGFyYWNodXRpc3Rfc3VidHlwZV9kZW5pZWQiLCJwcm9qZWN0aWxlX3N1YnR5cGVfZGVuaWVkIl0sInR5cGUiOiJvYmplY3QifSwiZGlmZmljdWx0eSI6eyJtYXhpbXVtIjo1LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJlbnRpdGllcyI6eyJpdGVtcyI6eyJvbmVPZiI6W3siYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7ImFnZV90aWNrcyI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJraW5kIjp7ImNvbnN0IjoiUFJPSkVDVElMRSJ9LCJwb3MiOnsiaXRlbXMiOmZhbHNlLCJtYXhJdGVtcyI6MiwibWluSXRlbXMiOjIsInByZWZpeEl0ZW1zIjpbeyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotOTIyMzM3MjAzNjg1NDc3NTgwOCwidHlwZSI6ImludGVnZXIifSx7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9XSwidHlwZSI6ImFycmF5In0sInNlcSI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJ2ZWwiOnsiaXRlbXMiOmZhbHNlLCJtYXhJdGVtcyI6MiwibWluSXRlbXMiOjIsInByZWZpeEl0ZW1zIjpbeyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotOTIyMzM3MjAzNjg1NDc3NTgwOCwidHlwZSI6ImludGVnZXIifSx7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9XSwidHlwZSI6ImFycmF5In19LCJyZXF1aXJlZCI6WyJhZ2VfdGlja3MiLCJraW5kIiwicG9zIiwic2VxIiwidmVsIl0sInR5cGUiOiJvYmplY3QifSx7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJhZ2VfdGlja3MiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwiZGlyZWN0aW9uIjp7ImVudW0iOlsiTEVGVF9UT19SSUdIVCIsIlJJR0hUX1RPX0xFRlQiXX0sImtpbmQiOnsiY29uc3QiOiJIRUxJQ09QVEVSIn0sImxhbmVfeV9xIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9LCJwb3MiOnsiaXRlbXMiOmZhbHNlLCJtYXhJdGVtcyI6MiwibWluSXRlbXMiOjIsInByZWZpeEl0ZW1zIjpbeyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotOTIyMzM3MjAzNjg1NDc3NTgwOCwidHlwZSI6ImludGVnZXIifSx7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9XSwidHlwZSI6ImFycmF5In0sInJlbGVhc2Vfc3RhdHVzIjp7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJhdHRlbXB0X3RpY2siOnsiYW55T2YiOlt7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0seyJ0eXBlIjoibnVsbCJ9XX0sImNoaWxkX2tpbmQiOnsiYW55T2YiOlt7ImVudW0iOlsiUEFSQUNIVVRJU1QiLCJCT01CIl19LHsidHlwZSI6Im51bGwifV19LCJvdXRjb21lIjp7ImFueU9mIjpbeyJlbnVtIjpbIkFETUlUVEVEIiwiR0xPQkFMX0NBUCIsIlNVQlRZUEVfQ0FQIl19LHsidHlwZSI6Im51bGwifV19LCJzdGF0dXMiOnsiZW51bSI6WyJOT05FIiwiQVJNRUQiLCJUUklHR0VSRUQiLCJTUEVOVCJdfSwidHJpZ2dlcl94X3EiOnsiYW55T2YiOlt7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9LHsidHlwZSI6Im51bGwifV19LCJ0cmlnZ2VyX3lfcSI6eyJhbnlPZiI6W3sibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn0seyJ0eXBlIjoibnVsbCJ9XX19LCJyZXF1aXJlZCI6WyJhdHRlbXB0X3RpY2siLCJjaGlsZF9raW5kIiwib3V0Y29tZSIsInN0YXR1cyIsInRyaWdnZXJfeF9xIiwidHJpZ2dlcl95X3EiXSwidHlwZSI6Im9iamVjdCJ9LCJzZXEiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwidmVsIjp7Iml0ZW1zIjpmYWxzZSwibWF4SXRlbXMiOjIsIm1pbkl0ZW1zIjoyLCJwcmVmaXhJdGVtcyI6W3sibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn0seyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotOTIyMzM3MjAzNjg1NDc3NTgwOCwidHlwZSI6ImludGVnZXIifV0sInR5cGUiOiJhcnJheSJ9fSwicmVxdWlyZWQiOlsiYWdlX3RpY2tzIiwia2luZCIsInBvcyIsInNlcSIsInZlbCIsImRpcmVjdGlvbiIsImxhbmVfeV9xIiwicmVsZWFzZV9zdGF0dXMiXSwidHlwZSI6Im9iamVjdCJ9LHsiYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7ImFnZV90aWNrcyI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJib2R5X3N0YXRlIjp7ImVudW0iOlsiRlJFRV9GQUxMIiwiQ0FOT1BZX0RFU0NFTlQiLCJVTkNPTlRST0xMRURfRkFMTCJdfSwia2luZCI6eyJjb25zdCI6IlBBUkFDSFVUSVNUIn0sInBvcyI6eyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjoyLCJtaW5JdGVtcyI6MiwicHJlZml4SXRlbXMiOlt7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9LHsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn1dLCJ0eXBlIjoiYXJyYXkifSwic2VxIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInZlbCI6eyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjoyLCJtaW5JdGVtcyI6MiwicHJlZml4SXRlbXMiOlt7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9LHsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn1dLCJ0eXBlIjoiYXJyYXkifX0sInJlcXVpcmVkIjpbImFnZV90aWNrcyIsImtpbmQiLCJwb3MiLCJzZXEiLCJ2ZWwiLCJib2R5X3N0YXRlIl0sInR5cGUiOiJvYmplY3QifSx7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJhZ2VfdGlja3MiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwiZGlyZWN0aW9uIjp7ImVudW0iOlsiTEVGVF9UT19SSUdIVCIsIlJJR0hUX1RPX0xFRlQiXX0sImtpbmQiOnsiY29uc3QiOiJCT01CRVIifSwicG9zIjp7Iml0ZW1zIjpmYWxzZSwibWF4SXRlbXMiOjIsIm1pbkl0ZW1zIjoyLCJwcmVmaXhJdGVtcyI6W3sibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn0seyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotOTIyMzM3MjAzNjg1NDc3NTgwOCwidHlwZSI6ImludGVnZXIifV0sInR5cGUiOiJhcnJheSJ9LCJyZWxlYXNlX3N0YXR1cyI6eyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiYXR0ZW1wdF90aWNrIjp7ImFueU9mIjpbeyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LHsidHlwZSI6Im51bGwifV19LCJjaGlsZF9raW5kIjp7ImFueU9mIjpbeyJlbnVtIjpbIlBBUkFDSFVUSVNUIiwiQk9NQiJdfSx7InR5cGUiOiJudWxsIn1dfSwib3V0Y29tZSI6eyJhbnlPZiI6W3siZW51bSI6WyJBRE1JVFRFRCIsIkdMT0JBTF9DQVAiLCJTVUJUWVBFX0NBUCJdfSx7InR5cGUiOiJudWxsIn1dfSwic3RhdHVzIjp7ImVudW0iOlsiTk9ORSIsIkFSTUVEIiwiVFJJR0dFUkVEIiwiU1BFTlQiXX0sInRyaWdnZXJfeF9xIjp7ImFueU9mIjpbeyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjotOTIyMzM3MjAzNjg1NDc3NTgwOCwidHlwZSI6ImludGVnZXIifSx7InR5cGUiOiJudWxsIn1dfSwidHJpZ2dlcl95X3EiOnsiYW55T2YiOlt7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9LHsidHlwZSI6Im51bGwifV19fSwicmVxdWlyZWQiOlsiYXR0ZW1wdF90aWNrIiwiY2hpbGRfa2luZCIsIm91dGNvbWUiLCJzdGF0dXMiLCJ0cmlnZ2VyX3hfcSIsInRyaWdnZXJfeV9xIl0sInR5cGUiOiJvYmplY3QifSwic2VxIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInZlbCI6eyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjoyLCJtaW5JdGVtcyI6MiwicHJlZml4SXRlbXMiOlt7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9LHsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn1dLCJ0eXBlIjoiYXJyYXkifX0sInJlcXVpcmVkIjpbImFnZV90aWNrcyIsImtpbmQiLCJwb3MiLCJzZXEiLCJ2ZWwiLCJkaXJlY3Rpb24iLCJyZWxlYXNlX3N0YXR1cyJdLCJ0eXBlIjoib2JqZWN0In0seyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiYWdlX3RpY2tzIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sImtpbmQiOnsiY29uc3QiOiJCT01CIn0sInBvcyI6eyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjoyLCJtaW5JdGVtcyI6MiwicHJlZml4SXRlbXMiOlt7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9LHsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn1dLCJ0eXBlIjoiYXJyYXkifSwic2VxIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInZlbCI6eyJpdGVtcyI6ZmFsc2UsIm1heEl0ZW1zIjoyLCJtaW5JdGVtcyI6MiwicHJlZml4SXRlbXMiOlt7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9LHsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn1dLCJ0eXBlIjoiYXJyYXkifX0sInJlcXVpcmVkIjpbImFnZV90aWNrcyIsImtpbmQiLCJwb3MiLCJzZXEiLCJ2ZWwiXSwidHlwZSI6Im9iamVjdCJ9XX0sInR5cGUiOiJhcnJheSJ9LCJpbnB1dF9zdGF0ZSI6eyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiZmlyZSI6eyJ0eXBlIjoiYm9vbGVhbiJ9LCJsZWZ0Ijp7InR5cGUiOiJib29sZWFuIn0sInJpZ2h0Ijp7InR5cGUiOiJib29sZWFuIn19LCJyZXF1aXJlZCI6WyJmaXJlIiwibGVmdCIsInJpZ2h0Il0sInR5cGUiOiJvYmplY3QifSwibGVmdF9jb3VudCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJuZXh0X2VudGl0eV9zZXEiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwibmV4dF9maXJlX3RpY2siOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwicGVuZGluZ19yZWxlYXNlcyI6eyJpdGVtcyI6eyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsiYXR0ZW1wdF90aWNrIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sImNoaWxkX2tpbmQiOnsiZW51bSI6WyJQQVJBQ0hVVElTVCIsIkJPTUIiXX0sImNoaWxkX3ZlbF94X3EiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn0sInBhcmVudF9zZXEiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwidHJpZ2dlcl94X3EiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTkyMjMzNzIwMzY4NTQ3NzU4MDgsInR5cGUiOiJpbnRlZ2VyIn0sInRyaWdnZXJfeV9xIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi05MjIzMzcyMDM2ODU0Nzc1ODA4LCJ0eXBlIjoiaW50ZWdlciJ9fSwicmVxdWlyZWQiOlsiYXR0ZW1wdF90aWNrIiwiY2hpbGRfa2luZCIsImNoaWxkX3ZlbF94X3EiLCJwYXJlbnRfc2VxIiwidHJpZ2dlcl94X3EiLCJ0cmlnZ2VyX3lfcSJdLCJ0eXBlIjoib2JqZWN0In0sInR5cGUiOiJhcnJheSJ9LCJyaWdodF9jb3VudCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJybmdfc3RhdGUiOnsibWF4aW11bSI6MTg0NDY3NDQwNzM3MDk1NTE2MTUsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInNjb3JlIjp7InR5cGUiOiJpbnRlZ2VyIn0sInNlc3Npb25faW5kZXgiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwic3Bhd25fZGVhZGxpbmVzIjp7ImFkZGl0aW9uYWxQcm9wZXJ0aWVzIjpmYWxzZSwicHJvcGVydGllcyI6eyJib21iZXJfdGljayI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJoZWxpY29wdGVyX3RpY2siOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifX0sInJlcXVpcmVkIjpbImJvbWJlcl90aWNrIiwiaGVsaWNvcHRlcl90aWNrIl0sInR5cGUiOiJvYmplY3QifSwidGVybWluYWxfY2F1c2UiOnsiYW55T2YiOlt7ImVudW0iOlsiQk9NQiIsIkxFRlRfT1ZFUlJVTiIsIlJJR0hUX09WRVJSVU4iXX0seyJ0eXBlIjoibnVsbCJ9XX0sInRpY2siOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6LTEsInR5cGUiOiJpbnRlZ2VyIn19LCJyZXF1aXJlZCI6WyJhcHBfc3RhdGUiLCJjYW5ub25fYW5nbGVfZGVnIiwiZGVuaWFsX2NvdW50ZXJzIiwiZGlmZmljdWx0eSIsImVudGl0aWVzIiwiaW5wdXRfc3RhdGUiLCJsZWZ0X2NvdW50IiwibmV4dF9lbnRpdHlfc2VxIiwibmV4dF9maXJlX3RpY2siLCJwZW5kaW5nX3JlbGVhc2VzIiwicmlnaHRfY291bnQiLCJybmdfc3RhdGUiLCJzY29yZSIsInNlc3Npb25faW5kZXgiLCJzcGF3bl9kZWFkbGluZXMiLCJ0ZXJtaW5hbF9jYXVzZSIsInRpY2siXSwidHlwZSI6Im9iamVjdCJ9Cg==
```

### trace-v1.json — 992 bytes — `7e644bfd6984a43d45fbee4c78d47b64e3fcc2f2de517c62a8154171b372e2ac`

```base64
eyIkaWQiOiJ1cm46b3BlcmF0aW9uLXNreXNoaWVsZDpzY2hlbWE6dHJhY2UtdjEiLCIkc2NoZW1hIjoiaHR0cHM6Ly9qc29uLXNjaGVtYS5vcmcvZHJhZnQvMjAyMC0xMi9zY2hlbWEiLCJvbmVPZiI6W3siYWRkaXRpb25hbFByb3BlcnRpZXMiOmZhbHNlLCJwcm9wZXJ0aWVzIjp7InNlc3Npb25fY291bnQiOnsibWF4aW11bSI6MTAwMDAsIm1pbmltdW0iOjAsInR5cGUiOiJpbnRlZ2VyIn0sInRyYWNlX2lkIjp7InBhdHRlcm4iOiJeW2EtejAtOV1bYS16MC05Ll8tXXswLDYzfSQiLCJ0eXBlIjoic3RyaW5nIn0sInR5cGUiOnsiY29uc3QiOiJ0cmFjZV9oZWFkZXIifSwidiI6eyJjb25zdCI6MX19LCJyZXF1aXJlZCI6WyJ2IiwidHlwZSIsInRyYWNlX2lkIiwic2Vzc2lvbl9jb3VudCJdLCJ0eXBlIjoib2JqZWN0In0seyJhZGRpdGlvbmFsUHJvcGVydGllcyI6ZmFsc2UsInByb3BlcnRpZXMiOnsia2luZCI6eyJlbnVtIjpbIkxFRlRfRE9XTiIsIkxFRlRfVVAiLCJSSUdIVF9ET1dOIiwiUklHSFRfVVAiLCJGSVJFX0RPV04iLCJGSVJFX1VQIiwiRU5URVJfRE9XTiIsIkVTQ19ET1dOIiwiQ0xPU0UiXX0sIm9yZGluYWwiOnsibWF4aW11bSI6OTIyMzM3MjAzNjg1NDc3NTgwNywibWluaW11bSI6MCwidHlwZSI6ImludGVnZXIifSwic2Vzc2lvbl9pbmRleCI6eyJtYXhpbXVtIjo5MjIzMzcyMDM2ODU0Nzc1ODA3LCJtaW5pbXVtIjowLCJ0eXBlIjoiaW50ZWdlciJ9LCJ0aWNrIjp7Im1heGltdW0iOjkyMjMzNzIwMzY4NTQ3NzU4MDcsIm1pbmltdW0iOi0xLCJ0eXBlIjoiaW50ZWdlciJ9LCJ0eXBlIjp7ImNvbnN0IjoiY29tbWFuZCJ9LCJ2Ijp7ImNvbnN0IjoxfX0sInJlcXVpcmVkIjpbInYiLCJ0eXBlIiwic2Vzc2lvbl9pbmRleCIsInRpY2siLCJvcmRpbmFsIiwia2luZCJdLCJ0eXBlIjoib2JqZWN0In1dLCJ0aXRsZSI6Ik9uZSBjYW5vbmljYWwgdHJhY2UtdjEgSlNPTkwgcmVjb3JkOyBzdHJlYW0gY29uc3RyYWludHMgYXJlIFJGQy0wMDIifQo=
```

## Appendix C — Exact complete 84-row fixture manifest

Decode without normalization to recover 21615 bytes:

```base64
eyJmaXh0dXJlcyI6W3siZGVyaXZhdGlvbl9tZXRob2QiOiJub3JtYXRpdmUtcmZjLWJ5dGVzIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvY2xpL2hlbHAudHh0IiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6IjFiM2I1YjYwODczM2I4YWJlOGY1NDM1MDM5OTFhOTQxZTZkYWNlYmE0ZDUzMmI0NmMxNzg5Mjk3NWI3YTUwYTQifSx7ImRlcml2YXRpb25fbWV0aG9kIjoibm9ybWF0aXZlLXJmYy1ieXRlcyIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL2NsaS9yZWplY3Rpb24tbWF0cml4Lmpzb24iLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiNGEyMjdmMWYxZWYwNWY0ODFjNjFkODdlY2FkMDVmNDg3MTBlNTQzMzUxZDk4ZDA1NGYxOTkwMTM3NzgwMDNhYSJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJub3JtYXRpdmUtcmZjLWJ5dGVzIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvY2xpL3ZhbGlkLW1hdHJpeC5qc29uIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6IjZhMDRmMDgxOGM0OGIzMTJiYzgwNTZmZDgwMTJkNGIwMTVmMjVlNTlmYjcxNGJmNTljZWEwMDk2MGEwNGVmMDkifSx7ImRlcml2YXRpb25fbWV0aG9kIjoibm9ybWF0aXZlLXJmYy1ieXRlcyIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL2NsaS92ZXJzaW9uLnR4dCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiI2ZmIwZDAzODFlNzRmZTlhNzExOTMyNjYyYWI3ODY2NzI4NmM3N2JhNDBkYWNkMzcyYWU4YjlkNDI5NmVlOGE2In0seyJkZXJpdmF0aW9uX21ldGhvZCI6Im5vcm1hdGl2ZS1yZmMtYnl0ZXMiLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy9lcnJvcnMvY2xvc2VkLWVudW1zLmpzb24iLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiOWE5MzczODFlNzk2ZmUzMDE5MTE3OTE2MjAyZGU0NzE1YjkzYWQxMDZhMzZmNjk2ZmQ3YTE5YjU2ODFlM2Y2NSJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJoYW5kLWRlcml2ZWQtc3RhdGUiLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy9lcnJvcnMvbGlmZWN5Y2xlLWVycm9ycy5qc29uIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6Ijc2MDZlODUzYWZhY2IzNjA0MDkyM2Y0ZGU5NzEzODg2MDI1NGJhOTE4ZWZiNGU0ZGZhNDQwYmY1MTM5OGZmZDUifSx7ImRlcml2YXRpb25fbWV0aG9kIjoidHJhY2UtY29uc3RydWN0aW9uIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvZXJyb3JzL3JlY29yZC1pbmRleC1ib3VuZGFyaWVzLmpzb24iLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiODVlZTRiNTFkNDhjZjZlZDNhOGU4ZWVlZjU2OGY1MjZiODg4ODJhN2RkMzdiMDhiNzNmZWNjMWRjM2FmYTc2ZiJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJ0cmFjZS1jb25zdHJ1Y3Rpb24iLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy9lcnJvcnMvdHJhY2UtcmVqZWN0aW9uLWV4cGVjdGF0aW9ucy5qc29uIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6ImVhYzY0MDM4OGViOWE2MmJjYjVkODg3OTAwMDAxYWRkYzhhYzY5YTI2NmMyNjY3OGE0MDU3Njk1YmQyMmM3N2UifSx7ImRlcml2YXRpb25fbWV0aG9kIjoiaGFuZC1kZXJpdmVkLXN0YXRlIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvZXZlbnRzL3R5cGUtMDAtaW5wdXRfY2hhbmdlZC5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiJmYmE2ZDM4NjcwY2RlYzljY2RjOGFjY2FmNDQwOGRmZThkMWEwYzRiNTY1MTQ4M2FhOWE4ODRlYWU1Yzc4MmRhIn0seyJkZXJpdmF0aW9uX21ldGhvZCI6ImhhbmQtZGVyaXZlZC1zdGF0ZSIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL2V2ZW50cy90eXBlLTAxLXByb2plY3RpbGVfc3Bhd25lZC5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiJmNGI2ZGE3ZmNmZmE3MTQ4ZThjZjk1ZmI2YWE4YmFiNGViZDQ2MDViYWQyYTNhZGNiZTU0NGY5N2NmNTlhYTdiIn0seyJkZXJpdmF0aW9uX21ldGhvZCI6ImhhbmQtZGVyaXZlZC1zdGF0ZSIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL2V2ZW50cy90eXBlLTAyLWRpZmZpY3VsdHlfY2hhbmdlZC5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiI0ODA4ZTNhNzFlMDE1YmEyODA2NzgwOTFjNTE4YzYwYzJmM2YyMDhhYjZhNjkyNzVlNjNkZDY1YjdlYTE1YTIxIn0seyJkZXJpdmF0aW9uX21ldGhvZCI6ImhhbmQtZGVyaXZlZC1zdGF0ZSIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL2V2ZW50cy90eXBlLTAzLWFpcmNyYWZ0X3NwYXduZWQuanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiZTA1YjcwYzQ3OGUyZGM3ZGNjYzUyNTdmOGMwZTViODJjZTA1ODU5ZDMwYTc3NmIxNzljNmQyY2Y2M2E3N2M3MiJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJoYW5kLWRlcml2ZWQtc3RhdGUiLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy9ldmVudHMvdHlwZS0wNC1zcGF3bl9kZW5pZWQuanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiNWFjNGUyNjQ3OWVjODdiMDc2ZGU1MTRlM2MyZmI4Yzk2Yjg2ZmMxNWJiOTdkMzhmYWQ5OWRkN2U3Y2JmYTUxZCJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJoYW5kLWRlcml2ZWQtc3RhdGUiLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy9ldmVudHMvdHlwZS0wNS1jaGlsZF9zcGF3bmVkLmpzb25sIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6IjFiZmUyZmJlOGIyMmViZjExN2M4MzczYzRkOGU0YTU0OTBiNmY2ODgyOTM2MjdjOTE1NWRmMzRkYmU3ZjFmMWMifSx7ImRlcml2YXRpb25fbWV0aG9kIjoiaGFuZC1kZXJpdmVkLXN0YXRlIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvZXZlbnRzL3R5cGUtMDYtY2hpbGRfcmVsZWFzZV9kZW5pZWQuanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiYTQxZDRlZWMwZjcxNzFlNTlkMzMwMjg0OTk5N2I0MGQ2Yjc5MWE4OWE2YzYzNDgxZTdhNDBhYWMzNDczYTA2NSJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJoYW5kLWRlcml2ZWQtc3RhdGUiLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy9ldmVudHMvdHlwZS0wNy1yZWxlYXNlX3RyaWdnZXJlZC5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiJjOGMyYTY4MmFlOTRiYjRiZDVlYzkyNzYyMGU3OTQ0YmE2ODBhZTA2NGVlMTE5YmNjMWNlMWY4MjJiNWM5ZTA2In0seyJkZXJpdmF0aW9uX21ldGhvZCI6ImhhbmQtZGVyaXZlZC1zdGF0ZSIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL2V2ZW50cy90eXBlLTA4LWJvZHlfc3RhdGVfY2hhbmdlZC5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiJlNGI3NDNlNmVjZWQyZTM0OGZiOGJmZDlkM2E1NTE3ZWIyNjU4MmUzYjMzNDUzZmU4MjdmZTc3N2RlYWEwNDVhIn0seyJkZXJpdmF0aW9uX21ldGhvZCI6ImhhbmQtZGVyaXZlZC1zdGF0ZSIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL2V2ZW50cy90eXBlLTA5LWJvZHlfc3RhdGVfY2hhbmdlZC5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiJmZjYzZWM5NDdmYzFjYmRiMjExNTVjZDUwYmJkYjk0NzljMWViN2E0Zjc2YWU1MWU1MzU2NTk4MTk3MzJhYWRlIn0seyJkZXJpdmF0aW9uX21ldGhvZCI6ImhhbmQtZGVyaXZlZC1zdGF0ZSIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL2V2ZW50cy90eXBlLTEwLWhpdF9yZXNvbHZlZC5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiJjY2JiNjc1YzQ5MzVmYjU1NmYzZTE2N2JhMzZjYjE4YzBkMDhlOTQ5NDljZmFiNjE1NzRkYjc3ZDQ2MDgxMmRhIn0seyJkZXJpdmF0aW9uX21ldGhvZCI6ImhhbmQtZGVyaXZlZC1zdGF0ZSIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL2V2ZW50cy90eXBlLTExLXNjb3JlX2NoYW5nZWQuanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiNzk4NjMwNTYxNTI2NjczNWI4MWFiZmI3NDA2NjA1Zjg2MWJkNTY5OTU1NWRmZmNmOGUxMTI5ZGEzYTMwOTlmMyJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJoYW5kLWRlcml2ZWQtc3RhdGUiLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy9ldmVudHMvdHlwZS0xMi1jYW5ub25faGl0Lmpzb25sIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6IjFkNWRjNmE3MmU3MWU5YjExMDgyZDc4ZTMyYjUxM2RiNjIyNmEzOTdkZjUyOTE1YWMyZGI1ZGQ0OWQxZTUzMmQifSx7ImRlcml2YXRpb25fbWV0aG9kIjoiaGFuZC1kZXJpdmVkLXN0YXRlIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvZXZlbnRzL3R5cGUtMTMtbGFuZGluZy5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiJjNTVkNmRjNGRiYjIwNTcxMDU5ZjlmNWQwNWY5NjZlZjJjYzg4MzU3ZGQ2OTVlMjQ1MTQwNzk2YzExZTFmNmZhIn0seyJkZXJpdmF0aW9uX21ldGhvZCI6ImhhbmQtZGVyaXZlZC1zdGF0ZSIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL2V2ZW50cy90eXBlLTE0LWdyb3VuZF9pbXBhY3QuanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiMGY2ZGNkMzNlMmZjY2MyNTcxOWQ2MmE3ZWEzYTg2MWU0MTg1MTc2NjQ5ODRlNDk5YmJhNTMzNDg2NDk2ZWFmOSJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJoYW5kLWRlcml2ZWQtc3RhdGUiLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy9ldmVudHMvdHlwZS0xNS1lbnRpdHlfY3VsbGVkLmpzb25sIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6ImEwNzU5ZDM3Yjk2NjVhOWRkODA4NWE2YmFkMWM0MTkxNWJmYWE0YmJhM2NhZjY0NDI2NGUwOTViMDdhYWI5MDQifSx7ImRlcml2YXRpb25fbWV0aG9kIjoiaGFuZC1kZXJpdmVkLXN0YXRlIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvZXZlbnRzL3R5cGUtMTYtdGVybWluYWxfc2VsZWN0ZWQuanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiODllM2E0M2U5N2M4YjdkMmIzYmM3MjY3N2I2ZTBhMTBkOGFjNTJlOTg2ZmUyMjgxZGJhZGMyN2FjMDY1MDE1YyJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJoYW5kLWRlcml2ZWQtc3RhdGUiLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy9nYW1lcGxheS9kaWZmaWN1bHR5LTcxOTkuanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiYzkwNDNjNDIyMjJjNDcwNjYzODI2NzkwMGFmYTJlZjA3MTYyNTQ2NDVmM2QyMmUwYjVjYTlmZDhiNjBkZWJkMCJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJoYW5kLWRlcml2ZWQtc3RhdGUiLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy9nYW1lcGxheS9kaWZmaWN1bHR5LTcyMDAuanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiNTVmM2VhZjNkZWJmNWM2YWZiN2E1ZDkwYWY0MDJkZmJkZTdmNzBhZDA2NmE5ZDhlZDQ1NjYzYzhhMWNjZmUzMSJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJoYW5kLWRlcml2ZWQtc3RhdGUiLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy9nYW1lcGxheS9mdWxsLXJlcGxheS1zaG9ydC5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiJjNjcwOGE2ZDAwMjA3ZmJmNmY3ZTU1OWYzYmNmMTliNWIzZWU4MDcyOTljZmQ1ZDZmMTRiOGFiOWZiODVjMjg5In0seyJkZXJpdmF0aW9uX21ldGhvZCI6ImhhbmQtZGVyaXZlZC1zdGF0ZSIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL2dhbWVwbGF5L2dhbWVvdmVyLWV4aXQtYm9tYi1zaGFyZWQuanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiMzQ0ZDFjOWM0M2QxYzgyNzc2NmYwOWJkNjlhNmJjNjA5MjQwZThkODExMWQzYzQ3MGY3ZGJkMDFmZTI2ZWRmNyJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJoYW5kLWRlcml2ZWQtc3RhdGUiLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy9nYW1lcGxheS9nYW1lb3Zlci1leGl0LWxlZnQtb3ZlcnJ1bi1zaGFyZWQuanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiN2VmOGIyMjczN2NhOTNkNWM1N2IxNTI3Y2MxOWRhYTg3ODYxYWJiNTAyYTJmYTFhNjFjMzJmZGMyNzA0NzRmMSJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJoYW5kLWRlcml2ZWQtc3RhdGUiLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy9nYW1lcGxheS9nYW1lb3Zlci1leGl0LXJpZ2h0LW92ZXJydW4tc2hhcmVkLmpzb25sIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6ImMzMzZiZmRkMWVlMzBmYTk4ZGNhYmU5NDU1MjlhMTY2ZDM0ZmRiN2NlNTE4NjgyNDNlYTQ1YjMyYmIzZmE1YjMifSx7ImRlcml2YXRpb25fbWV0aG9kIjoiaGFuZC1kZXJpdmVkLXN0YXRlIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvZ2FtZXBsYXkvZ2FtZW92ZXItcmVzdGFydC5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiI5ZWVhNGU1ODY4MmM5ZGY0MDhjZDJiNWQ3ZjAzODIzODllZGI2NmFkMTlmN2IzZWNkZjYxYjExMWRmYWViOGUxIn0seyJkZXJpdmF0aW9uX21ldGhvZCI6ImhhbmQtZGVyaXZlZC1zdGF0ZSIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL2dhbWVwbGF5L3BsYXlpbmctZXhpdC1sYXRlci1zaGFyZWQuanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiYzlhM2U4MzZlZGQ3MWY5YzY5MzA1MDJmMGZjNWUxNDA3YmIxOTgzMzg0ODk5M2ZkYWVmM2U0MWJlOTQ4YjM1NSJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJoYW5kLWRlcml2ZWQtc3RhdGUiLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy9nYW1lcGxheS9wbGF5aW5nLWV4aXQtdGljazAtc2hhcmVkLmpzb25sIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6IjhhMTUwNDM0Y2Y2YjlkY2IxOWU2OWRjNGRjYjIxMDZmNGYwMzYyY2VjYzQxNTk3MDk2Mzk1ZTZkMjcyMWVjOTYifSx7ImRlcml2YXRpb25fbWV0aG9kIjoiaGFuZC1kZXJpdmVkLXN0YXRlIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvZ2FtZXBsYXkvc3RhcnQtZW50ZXIuanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiNGE5YThlZjczNTVhYmM0ZGFjNWUyMTBiYWM3NGI5ZTc3MTE1NGFkODc1YWJmNmVmYjIwY2UyMGI1ZTllNTgyOCJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJub3JtYXRpdmUtcmZjLWJ5dGVzIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvZ2FtZXBsYXkvc3RhcnQtZXhpdC1zaGFyZWQuanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiOTRhNDNmODEzNTUyYzU5MzQzYzZlZTE3MWUwMmU1MDRhOTUzNzYxNmU3NjY2MGQ3MDZhYWYxMGNiMjYyZDFjNCJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJoYW5kLWRlcml2ZWQtc3RhdGUiLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy9nYW1lcGxheS90ZXJtaW5hbC1ib21iLmpzb25sIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6IjUxYTIxMWIyYzRkODc2YjliZGU1YThlZGViNTk5NTk4ZDY2ZmM2ZmE0YjQwZWJkNjE2OWYyNWVlN2RkZTY0NzEifSx7ImRlcml2YXRpb25fbWV0aG9kIjoiaGFuZC1kZXJpdmVkLXN0YXRlIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvZ2FtZXBsYXkvdGVybWluYWwtbGVmdC1vdmVycnVuLmpzb25sIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6IjdmYTA2ZGM2YTA5MDIwY2VhN2I1NWVmOGJhODRjNzA5YjM5NTFkZThiODZjYzJlMTgzOTExZTkzNTJiZmZkNTMifSx7ImRlcml2YXRpb25fbWV0aG9kIjoiaGFuZC1kZXJpdmVkLXN0YXRlIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvZ2FtZXBsYXkvdGVybWluYWwtcmlnaHQtb3ZlcnJ1bi5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiJmZjEzNTkxZWNjZmEzNjZlODlmNzQyYzQzZmYxNzYyNDM5NTdkZTI2ZWVmZDAwYzQwOGQzOGQxZjBmMGFhMWZlIn0seyJkZXJpdmF0aW9uX21ldGhvZCI6ImhhbmQtZGVyaXZlZC1zdGF0ZSIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL2xpdmUvbm9ybWFsaXphdGlvbi12ZWN0b3JzLmpzb24iLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiYTI1MjIyNTEwOWYyMjYxZDhlZDU5NTViZTdkY2JmZWI0ZDhiYjdmMmQ3ZTI1MmFiM2NhMjRjN2FiZmQyM2ZmMCJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJleGFjdC1yYXRpb25hbCIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL251bWVyaWMvYm91bmRlZC1yZWplY3Rpb24uanNvbiIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiI2OTc1MmM3ZjhmNmRiZDNhZjAxODA1YjgzN2Y4YTM1OTJhYzI3MTQ1NWY0NWU0MjgzOWEyYTY2NDBlZGZhNWYxIn0seyJkZXJpdmF0aW9uX21ldGhvZCI6ImV4YWN0LXJhdGlvbmFsIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvbnVtZXJpYy9kaXJlY3Rpb25zLXEzMC5qc29uIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6IjIxNWRiMTMyZjFmZjkxMzEyMDg1YTVhN2MwZDgxMTZiNDM3MzAyMTNlODM5OWE3MmFkMTM3NzlkMTgzZjk1YTYifSx7ImRlcml2YXRpb25fbWV0aG9kIjoiZXhhY3QtcmF0aW9uYWwiLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy9udW1lcmljL2ZpeGVkLXEtdmVjdG9ycy5qc29uIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6ImNmODNmYTU0NjA2YjU1YTllOTA2ODNhNDkyOThlMGMxZDNkODU2N2U4NWU3YmI3MjRhNzUwM2YxOTc5YjBlNjUifSx7ImRlcml2YXRpb25fbWV0aG9kIjoiZXhhY3QtcmF0aW9uYWwiLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy9udW1lcmljL2luY2x1c2l2ZS1lbmRwb2ludHMuanNvbiIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiIwNjdmY2FiODUwMDQ5MzRhMDkzMGIzYzA5YTQwZDhiYTI2YWRjYzMyNDhhOGEzOWIxYzYyYTMxY2ExNDI4MTBjIn0seyJkZXJpdmF0aW9uX21ldGhvZCI6ImV4YWN0LXJhdGlvbmFsIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvbnVtZXJpYy9wY2ctdmVjdG9ycy5qc29uIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6ImM2Yjc3MDc3YTljZjQ4M2YzNjJlZWNlN2M5ZTlhNTZlY2ZiMjc2ZTI1NGU0ZjNiYTZiYTczYzE3Mzg1MGZmYzUifSx7ImRlcml2YXRpb25fbWV0aG9kIjoiZmF1bHQtaW5qZWN0aW9uIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvb3V0cHV0L2ZhdWx0LW1hdHJpeC5qc29uIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6IjYwMTdiNjJmMTgzNWMyMzJhZWE5YmNlM2ZjNzJhZjI0Yjk3YTkwZGRmNmIwZThiMGYyYzI1YzE4YzgyOTI4YjEifSx7ImRlcml2YXRpb25fbWV0aG9kIjoiZmF1bHQtaW5qZWN0aW9uIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvb3V0cHV0L3BhdGgtbWF0cml4Lmpzb24iLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiMDkzYmUyYmVmZmQxZGY3MGFlODYwNWViZWQ2NjNlMGM1ZDQxYWJjNzA3ODNlNGE4N2MzNTNiNWM2NDBlYzIwMSJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJzY2hlbWFmcmVlemUtdjEiLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy9zY2hlbWFzL2NvbmZpZy12MS5qc29uIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6IjIyZTk2YTczOGI4OWM4N2JmNDdjMWMxMDhhMTNjNzkwMGY0OGVhY2ZkYjE1NjJhNTQ2OGM2ZjE2OTZlNDNjODAifSx7ImRlcml2YXRpb25fbWV0aG9kIjoic2NoZW1hZnJlZXplLXYxIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvc2NoZW1hcy9ldmVudHMtdjEuanNvbiIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiJjODhmNWQyZDZlZDM4N2FkMjFhZTIyYWZkNGEyMmMxYzkzMmNkNzQ5ZGYwZWVmZGZiMzBkOGI4ZjcyZjg2ZmIzIn0seyJkZXJpdmF0aW9uX21ldGhvZCI6InNjaGVtYWZyZWV6ZS12MSIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL3NjaGVtYXMvZml4dHVyZS1tYW5pZmVzdC12MS5qc29uIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6ImQzMGZkYTNmMWFhMjYzMDc4NGQxNzVjNjNiMzEyNDU1YzZmYTVkYmU3MGY4YmRiYmY5MDYwZTcyNjZhNjUxZDMifSx7ImRlcml2YXRpb25fbWV0aG9kIjoic2NoZW1hZnJlZXplLXYxIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvc2NoZW1hcy9zbmFwc2hvdC12MS5qc29uIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6Ijc5NTg0OGE0MDJhZTgwNDRjOGE3ZDc1YTRjOWU3NDM3NmI0MWFmMTA4MWMyMmY3MDY2ZTY2MTczOWIzNmIyNzMifSx7ImRlcml2YXRpb25fbWV0aG9kIjoic2NoZW1hZnJlZXplLXYxIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvc2NoZW1hcy90cmFjZS12MS5qc29uIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6IjdlNjQ0YmZkNjk4NGE0M2Q0NWZiZWU0Yzc4ZDQ3YjY0ZTNmY2MyZjJkZTUxN2M2MmE4MTU0MTcxYjM3MmUyYWMifSx7ImRlcml2YXRpb25fbWV0aG9kIjoidHJhY2UtY29uc3RydWN0aW9uIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvdHJhY2VzL2FjY2VwdGVkLWVxdWFsLXRpY2suanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiYjQzMTEyNGJiZTczOTBhMDg3NDZmYjBiOTI2OTJiZGMxYzU4YzZhMzRiMmI1OTcxZDNiOTNiZmNlZDY1ZmQ4MyJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJ0cmFjZS1jb25zdHJ1Y3Rpb24iLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy90cmFjZXMvYWNjZXB0ZWQtZ2FtZW92ZXItZXhpdC5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiIwNWYyMjJiMTkwMmNiNzA0MTJiOWQ1ZmViZGM4MDA5NzI4ZTJlM2Q0NTE1ZDk3ODFmYjcyNmE3ZTExOWY1N2M5In0seyJkZXJpdmF0aW9uX21ldGhvZCI6InRyYWNlLWNvbnN0cnVjdGlvbiIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL3RyYWNlcy9hY2NlcHRlZC1nYW1lb3Zlci1yZXN0YXJ0Lmpzb25sIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6ImM3ZmI0YzNhMWMxMDkyNWU1MjI3NTg1M2QwOWQ1OTQyMGIwMWZlZjZkYTNmNGU3OTJkNjBiMDdhZjBkYWNjMjQifSx7ImRlcml2YXRpb25fbWV0aG9kIjoidHJhY2UtY29uc3RydWN0aW9uIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvdHJhY2VzL2FjY2VwdGVkLW5hdHVyYWwtZ2FtZW92ZXItZW9mLmpzb25sIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6IjQ2YzcyYjE3ZWU0MGFhNGIxZjQyNDljMmY2ODc2N2FjY2NmZDU3MGQ4MGExYmJkNTE3MTJjNmQ3ZGY4YjgxM2UifSx7ImRlcml2YXRpb25fbWV0aG9kIjoidHJhY2UtY29uc3RydWN0aW9uIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvdHJhY2VzL2FjY2VwdGVkLW9uZS1zZXNzaW9uLWVvZi1wbGF5aW5nLmpzb25sIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6ImExM2RjMzk5ZmNhZDg5NTBiNzYwYmE2NTBmZGFlZmQ1Mjg0OWNkNmZmMjJlZDNkMDNkMzU1ZmE3MjY0OWVjNmUifSx7ImRlcml2YXRpb25fbWV0aG9kIjoidHJhY2UtY29uc3RydWN0aW9uIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvdHJhY2VzL2FjY2VwdGVkLXBsYXlpbmctZXhpdC5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiJmMjRkMTgyZmNiZmQ5MzhmMmZjNDRiYTMzYjkxMjNiMjVkYTJhYTczYjYyNTIyYTAzOTM4NzdjYWVlZTU2Zjc3In0seyJkZXJpdmF0aW9uX21ldGhvZCI6InRyYWNlLWNvbnN0cnVjdGlvbiIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL3RyYWNlcy9hY2NlcHRlZC1zdGFydC1leGl0LWNsb3NlLmpzb25sIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6IjIzMzBlNTgxZTE0YmEwMzdkN2M2YTE1Y2NjODM5YmZkNWRlMzRiNjc4ODA3MmNmOWJlNDhjMTdlOWRmOTRlMzEifSx7ImRlcml2YXRpb25fbWV0aG9kIjoidHJhY2UtY29uc3RydWN0aW9uIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvdHJhY2VzL2FjY2VwdGVkLXN0YXJ0LWV4aXQtZXNjLmpzb25sIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6ImNlNmE2ZThiMjkxYjUwZDVmYzY2M2I4ZjNhMzdiYzg3ZDI2MTA0NjM0YzhkYmEwYmRjMmY4MmJjYjg2OTA3ODgifSx7ImRlcml2YXRpb25fbWV0aG9kIjoidHJhY2UtY29uc3RydWN0aW9uIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvdHJhY2VzL2FjY2VwdGVkLXR3by1zZXNzaW9uLmpzb25sIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6Ijk2YmU2OGNjNjk0MTVhMzlhYWRmNmRjYWZjZTcyYmEzY2Y4ZDUxNWMyY2ZjZDczMTUwMTgxZTQ2YjY2NzM1ZDIifSx7ImRlcml2YXRpb25fbWV0aG9kIjoidHJhY2UtY29uc3RydWN0aW9uIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvdHJhY2VzL3JlamVjdC1ibGFuay1saW5lLmpzb25sIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6ImQ5MGZmZTQyZjkzNmMxYWYzY2Q2NjA0MTM5MzJiZTcxZjNjMDI5NzkwYzQxYTcxYmE0ZDZlODcyYTZmN2E2ODUifSx7ImRlcml2YXRpb25fbWV0aG9kIjoidHJhY2UtY29uc3RydWN0aW9uIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvdHJhY2VzL3JlamVjdC1ib20uanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiNDQxMGIwNjI4OWQwOGE2NDI4MGFlZjI5NTBlMGZmODdmOTU1NGI3YjZiOThjMTZhNGZmNGJkNzBhNjc4YmFiYiJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJ0cmFjZS1jb25zdHJ1Y3Rpb24iLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy90cmFjZXMvcmVqZWN0LWNvbW1hbmQtYWZ0ZXItZXhpdC5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiI3NWQ2OTYxNDg1ZTRlY2M2YTAzYTY5YWVmNTlhNDlhZjAzYjUyZmUwM2M4MjhjY2U3NDlkOWNkY2I4M2NkYTAwIn0seyJkZXJpdmF0aW9uX21ldGhvZCI6InRyYWNlLWNvbnN0cnVjdGlvbiIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL3RyYWNlcy9yZWplY3QtY3JsZi5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiIyMWNjNGVjMjMyNWU2NzM4NWFiZjlmNjc4YzEwNTgwNWExMDA3ZjExZTZkYjNlMGI3MjM2ZGY1YWE3NzFkNDg5In0seyJkZXJpdmF0aW9uX21ldGhvZCI6InRyYWNlLWNvbnN0cnVjdGlvbiIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL3RyYWNlcy9yZWplY3QtZHVwbGljYXRlLWtleS5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiJiY2RhZDVjNDJiNTgyY2RmYTlkZWU0ODFhMjA3OGY3MDY1ZjM4YWU2OGJkOGUxZTgzNDMwM2ZkYjg1ZTA4NWNkIn0seyJkZXJpdmF0aW9uX21ldGhvZCI6InRyYWNlLWNvbnN0cnVjdGlvbiIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL3RyYWNlcy9yZWplY3QtZW50ZXItcGxheWluZy5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiI0M2MzNDRkYjY1OTlhZDBlMTY5YjAzNjJkNmZlZTMxNjUwZDI3MjQzN2ViNGZhMjMzMzZjMWYyMDhkY2ZhYTBmIn0seyJkZXJpdmF0aW9uX21ldGhvZCI6InRyYWNlLWNvbnN0cnVjdGlvbiIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL3RyYWNlcy9yZWplY3QtZXNjLWNsb3NlLmpzb25sIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6ImI5ODVmOGQzMjdiMTlkODgyMTVmNjg0MjczZTQ5N2ZjYTFjZTQxYjczNDNhMWM1OTQ1NGE4NGE5NzZiOTk1YjIifSx7ImRlcml2YXRpb25fbWV0aG9kIjoidHJhY2UtY29uc3RydWN0aW9uIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvdHJhY2VzL3JlamVjdC1nYW1lb3Zlci1leGl0LWNvdW50ZWQuanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiOGVkNzE5NWMwMjJlMGNiMmJlMTlkYjczZmY0NjhlYWI5N2JmNDY3ZWUxMjlmMGIyOGE0MDdlYWRjNDNmZTRlZCJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJ0cmFjZS1jb25zdHJ1Y3Rpb24iLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy90cmFjZXMvcmVqZWN0LWhlbGQtY29uZmxpY3QuanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiZDQ2YTc4MjY4M2I2NDM3MmQwM2Q0NmVjZjRkYzg2YWU3N2RmNWIzOTEzYWRjODRjZGQ2Yzc0MTliNGFmOWE5MyJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJ0cmFjZS1jb25zdHJ1Y3Rpb24iLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy90cmFjZXMvcmVqZWN0LWhlbGQtb3JwaGFuLXVwLmpzb25sIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6IjlmYzJiMmVhODUxOTljNzM1NTQ1ZTZhOGEwY2YwYTdiM2UwMjJhNzkzZjIxZTEzZDdhM2ZkYjBiMjE0YjBmNWEifSx7ImRlcml2YXRpb25fbWV0aG9kIjoidHJhY2UtY29uc3RydWN0aW9uIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvdHJhY2VzL3JlamVjdC1qc29uLWludmFsaWQuanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiM2Q4MmM2MWE1NmRhNGQ4ZWUwM2NmNDNhYTRmYzQ4ZDcwOTY0Y2UxNTI5YzI2ZTc0YjZkODE2MDk5M2RhYjJhNyJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJ0cmFjZS1jb25zdHJ1Y3Rpb24iLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy90cmFjZXMvcmVqZWN0LWxpZmVjeWNsZS1oZWxkLmpzb25sIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6IjE4MDQ3NWVlNmY0YjA5MmY4MmU0YzA0N2UzODVjODc5NTI1NGMyNjQyM2Y5NzdiYmUxZTQ2MzhjNmE1NzkzYjUifSx7ImRlcml2YXRpb25fbWV0aG9kIjoidHJhY2UtY29uc3RydWN0aW9uIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvdHJhY2VzL3JlamVjdC1vcmRpbmFsLWdhcC5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiI5YWQwY2Q0ZjRkYTExZGE2ZmEyYTNiOTFlOGY1NGE4ZWQ3NTdhN2MyOWM2MjcyNWQzMDVjMjRmMzdhNzk0MjcxIn0seyJkZXJpdmF0aW9uX21ldGhvZCI6InRyYWNlLWNvbnN0cnVjdGlvbiIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL3RyYWNlcy9yZWplY3Qtb3V0LW9mLW9yZGVyLmpzb25sIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6IjdhMmQ1YWVjZmEwMTQwOWM3MmMxYzYxNzIzMTM0MDllOGYzNzkwZWI1ZDQyMTIyOGM3MThhM2FkYjBhNzI0ZjcifSx7ImRlcml2YXRpb25fbWV0aG9kIjoidHJhY2UtY29uc3RydWN0aW9uIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvdHJhY2VzL3JlamVjdC1yZXBlYXQtZG93bi5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiI0ZGExMTZhMDM4YjFiY2RkNmQzMzg2OGNkMGVjYTFmN2ZmMjdhNTRhNjc0MzQ1MWU1YTNlZDc4N2RlMjhlNGMyIn0seyJkZXJpdmF0aW9uX21ldGhvZCI6InRyYWNlLWNvbnN0cnVjdGlvbiIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL3RyYWNlcy9yZWplY3Qtc2Vjb25kLWhlYWRlci5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiJjMjYxMWQ1MDRlZWVhZDQzZGU5MTM1YzFlZTI1MDBjNzY3MzlkMzgwNGQwMTY1YmQzYjUxODllMjY2Mzg5MWI5In0seyJkZXJpdmF0aW9uX21ldGhvZCI6InRyYWNlLWNvbnN0cnVjdGlvbiIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL3RyYWNlcy9yZWplY3Qtc2Vzc2lvbi1jb3VudC5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiJmZTQwM2E2ZWM4NDZhNjgxY2ZkNDhlYTYzNTA4NWU3OWY2NmU2OTUzMzY1ZGY4NGQ0OWU0MTEyYjEyZWQ3OWQwIn0seyJkZXJpdmF0aW9uX21ldGhvZCI6InRyYWNlLWNvbnN0cnVjdGlvbiIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL3RyYWNlcy9yZWplY3Qtc2Vzc2lvbi1nYXAuanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiOGNmYmJlZjNiYjk2YjJiYmRhMmM4Y2ViMWQ3YzAyOGJjYzQzYmYyNjYxNGFkODRkMWY3MGZjMGVlYzg0NDcyYSJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJ0cmFjZS1jb25zdHJ1Y3Rpb24iLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy90cmFjZXMvcmVqZWN0LXNlc3Npb24temVyby1lbnRlci5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiJiODllMzRkYmZjOGU1ZWVlNzFmZDViZDU3MDg5MzgwZjAxMjBiZGUwN2JiNjg1M2EwM2MyZTNkYzRiMDBmOTU4In0seyJkZXJpdmF0aW9uX21ldGhvZCI6InRyYWNlLWNvbnN0cnVjdGlvbiIsImluZGVwZW5kZW50X3Jldmlld2VyIjoicGhhc2UwLW9yYWNsZS8yMDI2MDgwMy1iIiwicGF0aCI6ImZpeHR1cmVzL3RyYWNlcy9yZWplY3QtdGljay1idWRnZXQuanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiN2M1MWJiZDE1ODc0ZmE5ZDY3M2UzNWUzOTRiNzRjYTIwODlhYjFhYzNhMDU1MTJhY2IzMDhlOTAyY2Q3ODE1NCJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJ0cmFjZS1jb25zdHJ1Y3Rpb24iLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy90cmFjZXMvcmVqZWN0LXVuaWNvZGUtZXNjYXBlLmpzb25sIiwicmV2aWV3ZWRfYXQiOiIyMDI2LTA4LTAzVDIwOjMwOjAwWiIsInNoYTI1NiI6IjI3Njc3YzliMmFlZmQ0ODgyYTE2ZmZlMTBlMTI0ZDY5NDdjZTdiOWUxZTRiZGEwMzk5MWVhYmRkMDM1ZTBkYjgifSx7ImRlcml2YXRpb25fbWV0aG9kIjoidHJhY2UtY29uc3RydWN0aW9uIiwiaW5kZXBlbmRlbnRfcmV2aWV3ZXIiOiJwaGFzZTAtb3JhY2xlLzIwMjYwODAzLWIiLCJwYXRoIjoiZml4dHVyZXMvdHJhY2VzL3JlamVjdC11bmtub3duLWtpbmQuanNvbmwiLCJyZXZpZXdlZF9hdCI6IjIwMjYtMDgtMDNUMjA6MzA6MDBaIiwic2hhMjU2IjoiZjlmY2JlYjM1OGJmYTcxOWU3Y2JlMjY2MjFmZmYyZmUzNTQyNTg0ZTRiMjIzMGJlMTU0MjFjOTdhYjY4ZWRhOSJ9LHsiZGVyaXZhdGlvbl9tZXRob2QiOiJ0cmFjZS1jb25zdHJ1Y3Rpb24iLCJpbmRlcGVuZGVudF9yZXZpZXdlciI6InBoYXNlMC1vcmFjbGUvMjAyNjA4MDMtYiIsInBhdGgiOiJmaXh0dXJlcy90cmFjZXMvcmVqZWN0LXVua25vd24teC5qc29ubCIsInJldmlld2VkX2F0IjoiMjAyNi0wOC0wM1QyMDozMDowMFoiLCJzaGEyNTYiOiJmNzFhMDE0ZGYzZmRiOTlhNDI4NjlkMDYxNDYyYWY2ZDZhZDc4N2RmYTZiNzIzYjY1MmM0Yzg2NDFmNGUwMjlmIn1dLCJzY2hlbWFfdmVyc2lvbiI6MX0K
```

## Appendix D — Exact changed materialized fixture bytes

### fixtures/errors/record-index-boundaries.json — 1747 bytes — `85ee4b51d48cf6ed3a8e8eeef568f526b88882a7dd37b08b73fecc1dc3afa76f`

```base64
eyJwcm9kdWN0aW9uX2xpbWl0Ijo2NzEwODg2NCwicHJvZHVjdGlvbl92ZWN0b3JzIjpbeyJsZW5ndGgiOjY3MTA4ODY0LCJuYW1lIjoiZXhhY3QtbGltaXQtbm8tbGYiLCJwcmVmaXhfc2VnbWVudHMiOlt7ImJ5dGUiOjk3LCJjb3VudCI6NjcxMDg4NjR9XSwic2l6ZV9nYXRlIjoiUEFTUyJ9LHsiZXJyb3JfY29kZSI6IlRSQUNFX1NJWkVfTElNSVQiLCJsZW5ndGgiOjY3MTA4ODY1LCJuYW1lIjoib3Zlci1saW1pdC1ib20tcHJlZml4Iiwib3Zlcl9ieXRlIjoyMzksInByZWZpeF9zZWdtZW50cyI6W3siYnl0ZSI6OTcsImNvdW50Ijo2NzEwODg2NH1dLCJyZWNvcmRfaW5kZXgiOjF9LHsiZXJyb3JfY29kZSI6IlRSQUNFX1NJWkVfTElNSVQiLCJsZW5ndGgiOjY3MTA4ODY1LCJuYW1lIjoib3Zlci1saW1pdC1jciIsIm92ZXJfYnl0ZSI6MTMsInByZWZpeF9zZWdtZW50cyI6W3siYnl0ZSI6OTcsImNvdW50Ijo2NzEwODg2NH1dLCJyZWNvcmRfaW5kZXgiOjF9LHsiZXJyb3JfY29kZSI6IlRSQUNFX1NJWkVfTElNSVQiLCJsZW5ndGgiOjY3MTA4ODY1LCJuYW1lIjoib3Zlci1saW1pdC1pbnZhbGlkLXV0ZjgiLCJvdmVyX2J5dGUiOjI1NSwicHJlZml4X3NlZ21lbnRzIjpbeyJieXRlIjo5NywiY291bnQiOjY3MTA4ODY0fV0sInJlY29yZF9pbmRleCI6MX0seyJlcnJvcl9jb2RlIjoiVFJBQ0VfU0laRV9MSU1JVCIsImxlbmd0aCI6NjcxMDg4NjUsIm5hbWUiOiJvdmVyLWxpbWl0LWJsYW5rLWxpbmUtYnl0ZSIsIm92ZXJfYnl0ZSI6MTAsInByZWZpeF9zZWdtZW50cyI6W3siYnl0ZSI6OTcsImNvdW50Ijo2NzEwODg2NH1dLCJyZWNvcmRfaW5kZXgiOjF9LHsiZXJyb3JfY29kZSI6IlRSQUNFX1NJWkVfTElNSVQiLCJsZW5ndGgiOjY3MTA4ODY1LCJuYW1lIjoib3Zlci1saW1pdC1qc29uLWJ5dGUiLCJvdmVyX2J5dGUiOjEyMywicHJlZml4X3NlZ21lbnRzIjpbeyJieXRlIjo5NywiY291bnQiOjY3MTA4ODY0fV0sInJlY29yZF9pbmRleCI6MX0seyJlcnJvcl9jb2RlIjoiVFJBQ0VfU0laRV9MSU1JVCIsImxlbmd0aCI6NjcxMDg4NjUsIm5hbWUiOiJvdmVyLWxpbWl0LWFmdGVyLW9uZS1sZi1hdC1saW1pdCIsIm92ZXJfYnl0ZSI6MjU1LCJwcmVmaXhfc2VnbWVudHMiOlt7ImJ5dGUiOjk3LCJjb3VudCI6NjcxMDg4NjN9LHsiYnl0ZSI6MTAsImNvdW50IjoxfV0sInJlY29yZF9pbmRleCI6Mn0seyJlcnJvcl9jb2RlIjoiVFJBQ0VfU0laRV9MSU1JVCIsImxlbmd0aCI6NjcxMDg4NjUsIm5hbWUiOiJvdmVyLWxpbWl0LWFmdGVyLXR3by1sZnMiLCJvdmVyX2J5dGUiOjEzLCJwcmVmaXhfc2VnbWVudHMiOlt7ImJ5dGUiOjk3LCJjb3VudCI6MzM1NTQ0MzF9LHsiYnl0ZSI6MTAsImNvdW50IjoxfSx7ImJ5dGUiOjk4LCJjb3VudCI6MzM1NTQ0MzF9LHsiYnl0ZSI6MTAsImNvdW50IjoxfV0sInJlY29yZF9pbmRleCI6M31dLCJzbWFsbF9zZWFtX3ZlY3RvcnMiOlt7ImFjY2VwdGVkX3ByZWZpeF9iNjQiOiJZV0k9IiwibGltaXQiOjIsIm92ZXJfYnl0ZSI6OTksInJlY29yZF9pbmRleCI6MX0seyJhY2NlcHRlZF9wcmVmaXhfYjY0IjoiWVE9PSIsImxpbWl0IjoxLCJvdmVyX2J5dGUiOjEwLCJyZWNvcmRfaW5kZXgiOjF9LHsiYWNjZXB0ZWRfcHJlZml4X2I2NCI6IllRbz0iLCJsaW1pdCI6Miwib3Zlcl9ieXRlIjo5OCwicmVjb3JkX2luZGV4IjoyfSx7ImFjY2VwdGVkX3ByZWZpeF9iNjQiOiJZUXBpQ21OaiIsImxpbWl0Ijo3LCJvdmVyX2J5dGUiOjEwMCwicmVjb3JkX2luZGV4IjozfV19Cg==
```

### fixtures/gameplay/playing-exit-later-shared.jsonl — 1203 bytes — `c9a3e836edd71f9c6930502f0fc5e1407bb19833848993fdaef3e41be948b355`

```base64
eyJ2IjoxLCJ0aWNrIjo0MiwicGhhc2UiOjAsIm9yZGluYWwiOjAsInR5cGUiOiJzdGF0ZV90cmFuc2l0aW9uIiwiZW50aXR5X3NlcSI6bnVsbCwidGFyZ2V0X3NlcSI6bnVsbCwicGF5bG9hZCI6eyJjYXVzZSI6bnVsbCwiZnJvbSI6IlBMQVlJTkciLCJzZXNzaW9uX2luZGV4IjowLCJ0byI6IkVYSVQifX0KeyJ2IjoxLCJ0aWNrIjo0MiwicGhhc2UiOjAsIm9yZGluYWwiOjEsInR5cGUiOiJzbmFwc2hvdCIsImVudGl0eV9zZXEiOm51bGwsInRhcmdldF9zZXEiOm51bGwsInBheWxvYWQiOnsiYXBwX3N0YXRlIjoiRVhJVCIsImNhbm5vbl9hbmdsZV9kZWciOi05MCwiZGVuaWFsX2NvdW50ZXJzIjp7ImJvbWJfc3VidHlwZV9kZW5pZWQiOjAsImJvbWJlcl9zdWJ0eXBlX2RlbmllZCI6MCwiZ2xvYmFsX2NhcF9kZW5pZWQiOjAsImhlbGljb3B0ZXJfc3VidHlwZV9kZW5pZWQiOjAsInBhcmFjaHV0aXN0X3N1YnR5cGVfZGVuaWVkIjowLCJwcm9qZWN0aWxlX3N1YnR5cGVfZGVuaWVkIjowfSwiZGlmZmljdWx0eSI6MCwiZW50aXRpZXMiOlt7ImFnZV90aWNrcyI6OCwiZGlyZWN0aW9uIjoiTEVGVF9UT19SSUdIVCIsImtpbmQiOiJIRUxJQ09QVEVSIiwibGFuZV95X3EiOjQ1ODc1MjAsInBvcyI6WzEwMDAwMDAsNDU4NzUyMF0sInJlbGVhc2Vfc3RhdHVzIjp7ImF0dGVtcHRfdGljayI6bnVsbCwiY2hpbGRfa2luZCI6bnVsbCwib3V0Y29tZSI6bnVsbCwic3RhdHVzIjoiTk9ORSIsInRyaWdnZXJfeF9xIjpudWxsLCJ0cmlnZ2VyX3lfcSI6bnVsbH0sInNlcSI6MywidmVsIjpbNDkxNTIsMF19XSwiaW5wdXRfc3RhdGUiOnsiZmlyZSI6dHJ1ZSwibGVmdCI6ZmFsc2UsInJpZ2h0Ijp0cnVlfSwibGVmdF9jb3VudCI6MiwibmV4dF9lbnRpdHlfc2VxIjo1LCJuZXh0X2ZpcmVfdGljayI6NDQsInBlbmRpbmdfcmVsZWFzZXMiOlt7ImF0dGVtcHRfdGljayI6NDMsImNoaWxkX2tpbmQiOiJCT01CIiwiY2hpbGRfdmVsX3hfcSI6NjgyNjcsInBhcmVudF9zZXEiOjQsInRyaWdnZXJfeF9xIjoyNjIxNDQwMCwidHJpZ2dlcl95X3EiOjI2MjE0NDB9XSwicmlnaHRfY291bnQiOjEsInJuZ19zdGF0ZSI6MTIzNDU2Nzg5LCJzY29yZSI6MTAwLCJzZXNzaW9uX2luZGV4IjowLCJzcGF3bl9kZWFkbGluZXMiOnsiYm9tYmVyX3RpY2siOjE0NDAsImhlbGljb3B0ZXJfdGljayI6NTAwfSwidGVybWluYWxfY2F1c2UiOm51bGwsInRpY2siOjQyfX0K
```

## Appendix E — Exact D1 velocity vectors

```base64
eyJ2ZWN0b3JzIjpbeyJhZG1pdHRlZF92ZWwiOls2ODI2NywwXSwiYXR0ZW1wdF90aWNrIjo0MywiY2hpbGRfa2luZCI6IkJPTUIiLCJjaGlsZF92ZWxfeF9xIjo2ODI2NywicGFyZW50X2xpdmUiOmZhbHNlLCJwYXJlbnRfc2VxIjo0LCJ0cmlnZ2VyX3hfcSI6MjYyMTQ0MDAsInRyaWdnZXJfeV9xIjoyNjIxNDQwfSx7ImFkbWl0dGVkX3ZlbCI6Wy02ODI2NywwXSwiYXR0ZW1wdF90aWNrIjo0MywiY2hpbGRfa2luZCI6IkJPTUIiLCJjaGlsZF92ZWxfeF9xIjotNjgyNjcsInBhcmVudF9saXZlIjpmYWxzZSwicGFyZW50X3NlcSI6NSwidHJpZ2dlcl94X3EiOjI2MjE0NDAwLCJ0cmlnZ2VyX3lfcSI6MjYyMTQ0MH0seyJhZG1pdHRlZF92ZWwiOlswLDY1NTM2XSwiYXR0ZW1wdF90aWNrIjo0MywiY2hpbGRfa2luZCI6IlBBUkFDSFVUSVNUIiwiY2hpbGRfdmVsX3hfcSI6MCwicGFyZW50X2xpdmUiOmZhbHNlLCJwYXJlbnRfc2VxIjo2LCJ0cmlnZ2VyX3hfcSI6MTA0ODU3NjAsInRyaWdnZXJfeV9xIjo0NTg3NTIwfV19Cg==
```

## Appendix F — Exact required CandidateIdentity digest-field subset

```base64
eyJldmVudF9zY2hlbWFfZGlnZXN0IjoiYzg4ZjVkMmQ2ZWQzODdhZDIxYWUyMmFmZDRhMjJjMWM5MzJjZDc0OWRmMGVlZmRmYjMwZDhiOGY3MmY4NmZiMyIsImZpeHR1cmVfbWFuaWZlc3RfZGlnZXN0IjoiMTE1NDExNDMyMDdmOTNhM2I4ZWU5N2Q5ZDA0ZjNhNzBiMzlmYTQyNWE5MjlhM2FmN2I1YjZjMjEzNWYyOTUzNiIsInNuYXBzaG90X3NjaGVtYV9kaWdlc3QiOiI3OTU4NDhhNDAyYWU4MDQ0YzhhN2Q3NWE0YzllNzQzNzZiNDFhZjEwODFjMjJmNzA2NmU2NjE3MzliMzZiMjczIn0K
```

## Appendix G — Reproduction procedure

1. Decode or run Appendix A under the exact runtime prefix; verify all five lengths and digests.
2. Decode Appendix C; verify 84 rows, 21615 bytes, and SHA-256 `11541143207f93a3b8ee97d9d04f3a70b39fa425a929a3af7b5b6c2135f29536`.
3. Run Appendix H under the same runtime; it physically constructs all D3 boundary vectors and emits the same manifest.
4. Compare raw payload digests against EVID-043; exactly the four listed paths must differ.
5. Require packaged and fixture copies plus CandidateIdentity bindings to match Appendices B/C/F atomically after guarded authorization.

## Appendix H — Complete independent 84-row oracle generator

```python
import base64
import hashlib
import json
from collections import OrderedDict as O
from fractions import Fraction as F

REVIEWER = "phase0-oracle/20260803-b"
REVIEWED_AT = "2026-08-03T20:30:00Z"
MASK64 = (1 << 64) - 1
PCG_M = 6364136223846793005
PCG_I = 1442695040888963407
fixtures = {}
methods = {}

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def cjson(value):
    return (json.dumps(value, ensure_ascii=False, separators=(",", ":"), sort_keys=True) + "\n").encode()

def jline(value):
    return (json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n").encode()

def add(path, raw, method):
    assert path.startswith("fixtures/") and path not in fixtures
    assert isinstance(raw, bytes) and raw.endswith(b"\n")
    digest = sha(raw)
    if digest in {sha(x) for x in fixtures.values() if x is not None} | set(declared_digests.values()):
        raise AssertionError(("duplicate digest", path, digest))
    fixtures[path] = raw
    methods[path] = method

def add_digest(path, digest, method):
    assert path.startswith("fixtures/") and path not in fixtures
    assert len(digest) == 64
    fixtures[path] = None
    methods[path] = method
    declared_digests[path] = digest

declared_digests = {}

def pcg_step(state):
    old = state
    state = (old * PCG_M + PCG_I) & MASK64
    x = (((old >> 18) ^ old) >> 27) & 0xFFFFFFFF
    rot = (old >> 59) & 31
    out = ((x >> rot) | (x << ((-rot) & 31))) & 0xFFFFFFFF
    return state, out

def pcg_init(seed):
    state, _ = pcg_step(0)
    state = (state + seed) & MASK64
    state, _ = pcg_step(state)
    return state

def round_half_away(num, den):
    sign = -1 if num < 0 else 1
    a = abs(num)
    return sign * (a // den + (2 * (a % den) >= den))

def event(tick, phase, ordinal, typ, entity_seq, target_seq, payload):
    return O((
        ("v", 1), ("tick", tick), ("phase", phase), ("ordinal", ordinal),
        ("type", typ), ("entity_seq", entity_seq), ("target_seq", target_seq),
        ("payload", O((k, payload[k]) for k in sorted(payload))),
    ))

def zero_denials(**overrides):
    base = {
        "bomb_subtype_denied": 0, "bomber_subtype_denied": 0,
        "global_cap_denied": 0, "helicopter_subtype_denied": 0,
        "parachutist_subtype_denied": 0, "projectile_subtype_denied": 0,
    }
    base.update(overrides)
    return O((k, base[k]) for k in sorted(base))

def snapshot(app_state, session_index, tick, *, difficulty=0, score=0,
             left_count=0, right_count=0, rng_state=0, entities=None,
             pending=None, next_entity_seq=0, next_fire_tick=0,
             helicopter_tick=120, bomber_tick=1440, terminal_cause=None,
             denials=None, angle=-90, input_state=None):
    return O((
        ("app_state", app_state), ("cannon_angle_deg", angle),
        ("denial_counters", denials or zero_denials()),
        ("difficulty", difficulty), ("entities", entities or []),
        ("input_state", input_state or O((("fire", False), ("left", False), ("right", False)))),
        ("left_count", left_count), ("next_entity_seq", next_entity_seq),
        ("next_fire_tick", next_fire_tick), ("pending_releases", pending or []),
        ("right_count", right_count), ("rng_state", rng_state), ("score", score),
        ("session_index", session_index),
        ("spawn_deadlines", O((("bomber_tick", bomber_tick), ("helicopter_tick", helicopter_tick)))),
        ("terminal_cause", terminal_cause), ("tick", tick),
    ))

def stream(*records):
    return b"".join(jline(x) for x in records)

def trace_header(trace_id, session_count):
    return O((("v", 1), ("type", "trace_header"), ("trace_id", trace_id), ("session_count", session_count)))

def trace_cmd(session, tick, ordinal, kind):
    return O((("v", 1), ("type", "command"), ("session_index", session),
              ("tick", tick), ("ordinal", ordinal), ("kind", kind)))

def trace(*records):
    return stream(*records)

# Normative Appendix-A schema rows: independently verified in CPython 3.12.10.
for name, digest in {
    "config-v1.json": "22e96a738b89c87bf47c1c108a13c7900f48eacfdb1562a5468c6f1696e43c80",
    "events-v1.json": "c88f5d2d6ed387ad21ae22afd4a22c1c932cd749df0eefdfb30d8b8f72f86fb3",
    "fixture-manifest-v1.json": "d30fda3f1aa2630784d175c63b312455c6fa5dbe70f8bdbbf9060e7266a651d3",
    "snapshot-v1.json": "795848a402ae8044c8a7d75a4c9e74376b41af1081c22f7066e661739b36b273",
    "trace-v1.json": "7e644bfd6984a43d45fbee4c78d47b64e3fcc2f2de517c62a8154171b372e2ac",
}.items():
    add_digest("fixtures/schemas/" + name, digest, "schemafreeze-v1")

help_text = """usage: operation-skyshield [--interactive | --headless] [--config PATH] [--directions PATH] [--release-manifest PATH] [--gameplay-output DEST] [--diagnostic-summary DEST] [--overwrite] [--trace PATH --ticks T]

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
""".encode()
assert len(help_text) == 1084 and sha(help_text) == "1b3b5b608733b8abe8f543503991a941e6daceba4d532b46c17892975b7a50a4"
add("fixtures/cli/help.txt", help_text, "normative-rfc-bytes")
add("fixtures/cli/version.txt", b"operation-skyshield 1.0.0\n", "normative-rfc-bytes")

# Complete direction table.
PI_NUM = int("31415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679")
PI_DEN = 10 ** 100
S30 = 1 << 30
def direction_pair(degree):
    x = F(degree * PI_NUM, 180 * PI_DEN)
    x2 = x * x
    st, ct, sv, cv = x, F(1), F(0), F(0)
    for k in range(80):
        sv += st
        cv += ct
        st *= -x2 / F((2*k+2)*(2*k+3))
        ct *= -x2 / F((2*k+1)*(2*k+2))
    return [round_half_away(cv.numerator * S30, cv.denominator),
            round_half_away(sv.numerator * S30, sv.denominator)]
directions = {str(d): direction_pair(d) for d in range(-165, -14)}
direction_raw = cjson(directions)
assert len(direction_raw) == 4561 and sha(direction_raw) == "215db132f1ff91312085a5a7c0d8116b43730213e8399a72ad13779d183f95a6"
add("fixtures/numeric/directions-q30.json", direction_raw, "exact-rational")

# PCG and numeric primitive vectors.
pcg_vectors = []
for seed in [0, 1, 1981, 1982, MASK64]:
    state = pcg_init(seed)
    outputs = []
    for _ in range(6):
        state, out = pcg_step(state)
        outputs.append(out)
    pcg_vectors.append({"expanded_state": pcg_init(seed), "first_outputs": outputs, "seed": seed})
add("fixtures/numeric/pcg-vectors.json", cjson({"algorithm":"pcg-xsh-rr-64-32-fixed-v1","vectors":pcg_vectors}), "exact-rational")

state = pcg_init(4)
after1, raw1 = pcg_step(state)
after2, raw2 = pcg_step(after1)
add("fixtures/numeric/bounded-rejection.json", cjson({
    "accepted_raw": raw2, "initial_state": state, "n": 2147483649,
    "rejected_raw": raw1, "result": raw2 % 2147483649,
    "state_after_accepted": after2, "state_after_rejected": after1,
    "threshold": 2147483647,
}), "exact-rational")

add("fixtures/numeric/inclusive-endpoints.json", cjson({"vectors":[
    {"range":[384,480],"threshold":35,"raw_lower":97,"mapped_lower":384,"raw_upper":96,"mapped_upper":480},
    {"range":[160,640],"threshold":451,"raw_lower":481,"mapped_lower":160,"raw_upper":480,"mapped_upper":640},
    {"range":[1200,1920],"threshold":578,"raw_lower":721,"mapped_lower":1200,"raw_upper":720,"mapped_upper":1920},
]}), "exact-rational")

add("fixtures/numeric/fixed-q-vectors.json", cjson({
    "collision": {
        "body_cross_current_center_q":35389440,"body_cross_prior_center_max_q":35389439,
        "circle_rect_miss_center_x_q":24182783,"circle_rect_touch_center_x_q":24182784,
        "circle_circle_miss_d2":347893530625,"circle_circle_touch_d2":347892350976,
        "centerline_left_q":26214334,"centerline_right_q":26214400,
    },
    "decimal_q16":{"-0.00001":-1,"0.00000762939453125":1,"399.999":26214334,"400":26214400,"42":2752512,"552":36175872},
    "per_tick":{"accel_220":1001,"speed_90":49152,"speed_220":120149,"speed_520":283989},
    "q30_multiply":[
        {"angle":-165,"origin":[-2658722,-712403],"velocity":[-274312,-73502]},
        {"angle":-90,"origin":[0,-2752512],"velocity":[0,-283989]},
        {"angle":-15,"origin":[2658722,-712403],"velocity":[274312,-73502]},
    ],
    "round_half_away":[[1,2,1],[3,2,2],[-1,2,-1],[-3,2,-2],[1,3,0],[-1,3,0],[0,7,0]],
}), "exact-rational")

# Core lifecycle streams.
s1981 = pcg_init(1981)
s1982 = pcg_init(1982)
start_enter = stream(
    event(-1,0,0,"state_transition",None,None,{"cause":None,"from":"START","session_index":0,"to":"PLAYING"}),
    event(-1,0,1,"snapshot",None,None,snapshot("PLAYING",0,0,rng_state=s1981)),
)
add("fixtures/gameplay/start-enter.jsonl", start_enter, "hand-derived-state")
start_exit = stream(
    event(-1,0,0,"state_transition",None,None,{"cause":None,"from":"START","session_index":0,"to":"EXIT"}),
    event(-1,0,1,"snapshot",None,None,snapshot("EXIT",0,-1)),
)
add("fixtures/gameplay/start-exit-shared.jsonl", start_exit, "normative-rfc-bytes")
playing_exit0 = stream(
    event(0,0,0,"state_transition",None,None,{"cause":None,"from":"PLAYING","session_index":0,"to":"EXIT"}),
    event(0,0,1,"snapshot",None,None,snapshot("EXIT",0,0,rng_state=s1981)),
)
add("fixtures/gameplay/playing-exit-tick0-shared.jsonl", playing_exit0, "hand-derived-state")

release_status = O((("attempt_tick",None),("child_kind",None),("outcome",None),("status","NONE"),("trigger_x_q",None),("trigger_y_q",None)))
helicopter = O((("age_ticks",8),("direction","LEFT_TO_RIGHT"),("kind","HELICOPTER"),("lane_y_q",4587520),("pos",[1000000,4587520]),("release_status",release_status),("seq",3),("vel",[49152,0])))
pending = [O((("attempt_tick",43),("child_kind","BOMB"),("child_vel_x_q",68267),("parent_seq",4),("trigger_x_q",26214400),("trigger_y_q",2621440)))]
playing_exit_later = stream(
    event(42,0,0,"state_transition",None,None,{"cause":None,"from":"PLAYING","session_index":0,"to":"EXIT"}),
    event(42,0,1,"snapshot",None,None,snapshot("EXIT",0,42,difficulty=0,score=100,left_count=2,right_count=1,rng_state=123456789,entities=[helicopter],pending=pending,next_entity_seq=5,next_fire_tick=44,helicopter_tick=500,bomber_tick=1440,input_state=O((("fire",True),("left",False),("right",True))))),
)
add("fixtures/gameplay/playing-exit-later-shared.jsonl", playing_exit_later, "hand-derived-state")

def terminal_stream(cause):
    if cause == "BOMB":
        pre = [event(0,6,0,"cannon_hit",0,None,{"session_index":0})]
        left = right = 0
    else:
        side = "LEFT" if cause == "LEFT_OVERRUN" else "RIGHT"
        pre = [event(0,7,0,"landing",0,None,{"from_count":5,"session_index":0,"side":side,"to_count":6})]
        left, right = ((6,0) if side == "LEFT" else (0,6))
    pre.extend([
        event(0,9,1,"terminal_selected",None,None,{"cause":cause,"left_count":left,"right_count":right,"session_index":0}),
        event(0,9,2,"state_transition",None,None,{"cause":cause,"from":"PLAYING","session_index":0,"to":"GAME_OVER"}),
        event(0,10,3,"snapshot",None,None,snapshot("GAME_OVER",0,1,left_count=left,right_count=right,rng_state=s1981,next_entity_seq=1,terminal_cause=cause)),
    ])
    return stream(*pre)

for cause in ["BOMB","LEFT_OVERRUN","RIGHT_OVERRUN"]:
    add("fixtures/gameplay/terminal-" + cause.lower().replace("_","-") + ".jsonl", terminal_stream(cause), "hand-derived-state")

def gameover_exit(cause, left, right):
    return stream(
        event(-1,0,0,"state_transition",None,None,{"cause":None,"from":"GAME_OVER","session_index":0,"to":"EXIT"}),
        event(-1,0,1,"snapshot",None,None,snapshot("EXIT",0,1,left_count=left,right_count=right,rng_state=s1981,next_entity_seq=1,terminal_cause=cause)),
    )
for cause,left,right in [("BOMB",0,0),("LEFT_OVERRUN",6,0),("RIGHT_OVERRUN",0,6)]:
    add("fixtures/gameplay/gameover-exit-"+cause.lower().replace("_","-")+"-shared.jsonl", gameover_exit(cause,left,right), "hand-derived-state")

restart = stream(
    event(-1,0,0,"state_transition",None,None,{"cause":None,"from":"GAME_OVER","session_index":1,"to":"PLAYING"}),
    event(-1,0,1,"snapshot",None,None,snapshot("PLAYING",1,0,rng_state=s1982)),
)
add("fixtures/gameplay/gameover-restart.jsonl", restart, "hand-derived-state")

tick0 = stream(event(0,10,0,"snapshot",None,None,snapshot("PLAYING",0,1,rng_state=s1981)))
playing_exit1 = stream(
    event(1,0,0,"state_transition",None,None,{"cause":None,"from":"PLAYING","session_index":0,"to":"EXIT"}),
    event(1,0,1,"snapshot",None,None,snapshot("EXIT",0,1,rng_state=s1981)),
)
add("fixtures/gameplay/full-replay-short.jsonl", start_enter + tick0 + playing_exit1, "hand-derived-state")

add("fixtures/gameplay/difficulty-7199.jsonl", stream(event(7199,10,0,"snapshot",None,None,snapshot("PLAYING",0,7200,rng_state=s1981,helicopter_tick=9000,bomber_tick=10000))), "hand-derived-state")
add("fixtures/gameplay/difficulty-7200.jsonl", stream(
    event(7200,2,0,"difficulty_changed",None,None,{"from":0,"session_index":0,"to":1}),
    event(7200,10,1,"snapshot",None,None,snapshot("PLAYING",0,7201,difficulty=1,rng_state=s1981,helicopter_tick=9000,bomber_tick=10000)),
), "hand-derived-state")

# One valid isolated record for every event branch/type. Snapshot is already covered above.
event_samples = [
    event(0,1,0,"input_changed",None,None,{"key":"LEFT","pressed":True,"session_index":0}),
    event(0,1,0,"projectile_spawned",1,None,{"pos":[26214400,33423360],"session_index":0,"vel":[0,-283989]}),
    event(0,2,0,"difficulty_changed",None,None,{"from":0,"session_index":0,"to":1}),
    event(120,3,0,"aircraft_spawned",2,None,{"direction":"LEFT_TO_RIGHT","kind":"HELICOPTER","pos":[-2097153,4587520],"session_index":0,"vel":[49152,0]}),
    event(120,3,0,"spawn_denied",None,None,{"kind":"HELICOPTER","reason":"SUBTYPE_CAP","retry_tick":180,"session_index":0}),
    event(121,3,0,"child_spawned",3,2,{"kind":"PARACHUTIST","pos":[10485760,4587520],"session_index":0,"vel":[0,65536]}),
    event(121,3,0,"child_release_denied",None,None,{"attempt_tick":121,"child_type":"parachutist","parent_seq":2,"reason":"subtype_cap","session_index":0}),
    event(120,4,0,"release_triggered",2,None,{"attempt_tick":121,"child_type":"PARACHUTIST","session_index":0,"trigger_pos":[10485760,4587520]}),
    event(10,4,0,"body_state_changed",3,None,{"from":"FREE_FALL","reason":"CANOPY_OPEN","session_index":0,"to":"CANOPY_DESCENT"}),
    event(20,5,0,"body_state_changed",3,1,{"from":"CANOPY_DESCENT","reason":"CANOPY_HIT","session_index":0,"to":"UNCONTROLLED_FALL"}),
    event(20,5,0,"hit_resolved",1,3,{"score_delta":10,"session_index":0,"target_component":"CANOPY"}),
    event(20,5,0,"score_changed",None,None,{"delta":10,"from":0,"session_index":0,"to":10}),
    event(30,6,0,"cannon_hit",4,None,{"session_index":0}),
    event(40,7,0,"landing",3,None,{"from_count":5,"session_index":0,"side":"LEFT","to_count":6}),
    event(40,7,0,"ground_impact",3,None,{"kind":"PARACHUTIST","session_index":0,"state":"UNCONTROLLED_FALL"}),
    event(50,8,0,"entity_culled",1,None,{"kind":"PROJECTILE","reason":"LIFETIME","session_index":0}),
    event(60,9,0,"terminal_selected",None,None,{"cause":"BOMB","left_count":0,"right_count":0,"session_index":0}),
]
for i, record in enumerate(event_samples):
    add(f"fixtures/events/type-{i:02d}-{record['type']}.jsonl", stream(record), "hand-derived-state")

# Trace inputs: accepted families.
accepted_traces = {
    "start-exit-esc": trace(trace_header("start-exit-esc-v1",0),trace_cmd(0,-1,0,"ESC_DOWN")),
    "start-exit-close": trace(trace_header("start-exit-close-v1",0),trace_cmd(0,-1,0,"CLOSE")),
    "one-session-eof-playing": trace(trace_header("one-session-eof-playing-v1",1),trace_cmd(0,-1,0,"ENTER_DOWN")),
    "natural-gameover-eof": trace(trace_header("natural-gameover-eof-v1",1),trace_cmd(0,-1,0,"ENTER_DOWN")),
    "playing-exit": trace(trace_header("playing-exit-v1",1),trace_cmd(0,-1,0,"ENTER_DOWN"),trace_cmd(0,2,0,"ESC_DOWN")),
    "gameover-restart": trace(trace_header("gameover-restart-v1",2),trace_cmd(0,-1,0,"ENTER_DOWN"),trace_cmd(1,-1,0,"ENTER_DOWN")),
    "gameover-exit": trace(trace_header("gameover-exit-v1",1),trace_cmd(0,-1,0,"ENTER_DOWN"),trace_cmd(1,-1,0,"ESC_DOWN")),
    "two-session": trace(trace_header("two-session-v1",2),trace_cmd(0,-1,0,"ENTER_DOWN"),trace_cmd(1,-1,0,"ENTER_DOWN"),trace_cmd(1,0,0,"ESC_DOWN")),
    "equal-tick": trace(trace_header("equal-tick-v1",1),trace_cmd(0,-1,0,"ENTER_DOWN"),trace_cmd(0,0,0,"LEFT_DOWN"),trace_cmd(0,0,1,"FIRE_DOWN"),trace_cmd(0,1,0,"LEFT_UP"),trace_cmd(0,1,1,"FIRE_UP"),trace_cmd(0,2,0,"ESC_DOWN")),
}
for name, raw in accepted_traces.items():
    add("fixtures/traces/accepted-"+name+".jsonl",raw,"trace-construction")

# Rejection traces and their exact expected sanitized records.
rejections = []
def error_record(code, cls, index, stage, tick=None):
    return jline(O((("error_code",code),("exception_class",cls),("record_index",index),("stage",stage),("tick",tick))))
def add_reject(name, raw, code, index):
    path="fixtures/traces/reject-"+name+".jsonl"
    add(path,raw,"trace-construction")
    rejections.append({"error":error_record(code,"TRACE_ERROR",index,"TRACE_VALIDATE").decode(),"input_path":path})

add_reject("crlf",accepted_traces["start-exit-esc"].replace(b"\n",b"\r\n"),"TRACE_CRLF",1)
add_reject("ordinal-gap",trace(trace_header("ordinal-gap-v1",1),trace_cmd(0,-1,0,"ENTER_DOWN"),trace_cmd(0,0,1,"FIRE_DOWN")),"TRACE_ORDINAL_GAP",3)
add_reject("held-orphan-up",trace(trace_header("held-orphan-up-v1",1),trace_cmd(0,-1,0,"ENTER_DOWN"),trace_cmd(0,0,0,"FIRE_UP")),"TRACE_HELD_ORPHAN_UP",3)
add_reject("enter-playing",trace(trace_header("enter-playing-v1",2),trace_cmd(0,-1,0,"ENTER_DOWN"),trace_cmd(0,0,0,"ENTER_DOWN")),"TRACE_LIFECYCLE_MIX",3)
add_reject("esc-close",trace(trace_header("esc-close-v1",1),trace_cmd(0,-1,0,"ENTER_DOWN"),trace_cmd(0,0,0,"ESC_DOWN"),trace_cmd(0,0,1,"CLOSE")),"TRACE_LIFECYCLE_MIX",4)
add_reject("lifecycle-held",trace(trace_header("lifecycle-held-v1",1),trace_cmd(0,-1,0,"ENTER_DOWN"),trace_cmd(0,0,0,"ESC_DOWN"),trace_cmd(0,0,1,"LEFT_DOWN")),"TRACE_LIFECYCLE_MIX",4)
add_reject("session-gap",trace(trace_header("session-gap-v1",2),trace_cmd(0,-1,0,"ENTER_DOWN"),trace_cmd(2,-1,0,"ENTER_DOWN")),"TRACE_SESSION_GAP",3)
add_reject("session-count",trace(trace_header("start-exit-esc-v1",1),trace_cmd(0,-1,0,"ESC_DOWN")),"TRACE_SESSION_COUNT_MISMATCH",1)
add_reject("session-zero-enter",trace(trace_header("session-zero-enter-v1",0),trace_cmd(0,-1,0,"ENTER_DOWN")),"TRACE_SESSION_COUNT_MISMATCH",1)
add_reject("out-of-order",trace(trace_header("out-of-order-v1",1),trace_cmd(0,-1,0,"ENTER_DOWN"),trace_cmd(0,1,0,"FIRE_DOWN"),trace_cmd(0,0,0,"LEFT_DOWN")),"TRACE_ORDER",4)
add_reject("tick-budget",trace(trace_header("tick-budget-v1",1),trace_cmd(0,-1,0,"ENTER_DOWN"),trace_cmd(0,3,0,"FIRE_DOWN")),"TRACE_TICK_BUDGET",3)
unknown = b'{"v":1,"type":"trace_header","trace_id":"unknown-x-v1","session_count":0,"x":1}\n'
add_reject("unknown-x",unknown,"TRACE_RECORD_SHAPE",1)
dup = b'{"v":1,"type":"trace_header","trace_id":"dup-key-v1","session_count":0}\n{"v":1,"type":"command","session_index":0,"tick":-1,"ordinal":0,"kind":"ESC_DOWN","kind":"CLOSE"}\n'
add_reject("duplicate-key",dup,"TRACE_DUPLICATE_KEY",2)
noncanonical = b'{"v":1,"type":"trace_header","trace_id":"unicode-\\u00e9-v1","session_count":0}\n'
add_reject("unicode-escape",noncanonical,"TRACE_NONCANONICAL_JSON",1)
second_header = trace(trace_header("second-header-v1",0),trace_header("again-v1",0))
add_reject("second-header",second_header,"TRACE_HEADER_DUPLICATE",2)
blank = jline(trace_header("blank-v1",0))+b"\n"+jline(trace_cmd(0,-1,0,"ESC_DOWN"))
add_reject("blank-line",blank,"TRACE_BLANK_LINE",2)
add_reject("bom",b"\xef\xbb\xbf"+accepted_traces["start-exit-esc"],"TRACE_BOM",1)
add_reject("json-invalid",b'{"v":1,"type":"trace_header"\n',"TRACE_JSON_INVALID",1)
add_reject("unknown-kind",trace(trace_header("unknown-kind-v1",1),trace_cmd(0,-1,0,"ENTER_DOWN"),trace_cmd(0,0,0,"JUMP")),"TRACE_UNKNOWN_KIND",3)
add_reject("repeat-down",trace(trace_header("repeat-down-v1",1),trace_cmd(0,-1,0,"ENTER_DOWN"),trace_cmd(0,0,0,"LEFT_DOWN"),trace_cmd(0,1,0,"LEFT_DOWN")),"TRACE_HELD_REPEAT_DOWN",4)
add_reject("held-conflict",trace(trace_header("held-conflict-v1",1),trace_cmd(0,-1,0,"ENTER_DOWN"),trace_cmd(0,0,0,"LEFT_DOWN"),trace_cmd(0,0,1,"LEFT_UP")),"TRACE_HELD_CONFLICT",4)
add_reject("command-after-exit",trace(trace_header("command-after-exit-v1",0),trace_cmd(0,-1,0,"ESC_DOWN"),trace_cmd(0,0,0,"FIRE_DOWN")),"TRACE_COMMAND_AFTER_EXIT",3)
add_reject("gameover-exit-counted",trace(trace_header("gameover-exit-counted-v1",2),trace_cmd(0,-1,0,"ENTER_DOWN"),trace_cmd(1,-1,0,"ESC_DOWN")),"TRACE_SESSION_COUNT_MISMATCH",1)
add("fixtures/errors/trace-rejection-expectations.json",cjson({"cases":rejections}),"trace-construction")

# Dynamic lifecycle rejection cases with exact stderr bytes.
dynamic_errors = {
    "advance_after_exit": error_record("LIFECYCLE_ADVANCE_AFTER_EXIT","LIFECYCLE_ERROR",None,"SIMULATE",0).decode(),
    "unreachable_command_line_3": error_record("LIFECYCLE_UNREACHABLE_COMMAND","LIFECYCLE_ERROR",3,"SIMULATE",1).decode(),
    "command_group_after_init": error_record("COMMAND_GROUP_INVALID","LIFECYCLE_ERROR",None,"SIMULATE",0).decode(),
}
add("fixtures/errors/lifecycle-errors.json",cjson(dynamic_errors),"hand-derived-state")

# Raw-size and record-index precedence vectors, including ADR-002 D3's production ceiling.
TRACE_LIMIT = 67108864
def size_gate(raw, limit=TRACE_LIMIT):
    if len(raw) <= limit: return {"outcome":"PASS","record_index":None}
    return {"error_code":"TRACE_SIZE_LIMIT","outcome":"REJECT","record_index":1+raw[:limit].count(b"\n")}
assert size_gate(b"a"*TRACE_LIMIT)=={"outcome":"PASS","record_index":None}
for over_byte in [0xEF,0x0D,0xFF,0x0A,0x7B]:
    assert size_gate(b"a"*TRACE_LIMIT+bytes([over_byte]))=={"error_code":"TRACE_SIZE_LIMIT","outcome":"REJECT","record_index":1}
assert size_gate(b"a"*(TRACE_LIMIT-1)+b"\n"+b"\xff")=={"error_code":"TRACE_SIZE_LIMIT","outcome":"REJECT","record_index":2}
assert size_gate(b"a"*(TRACE_LIMIT//2-1)+b"\n"+b"b"*(TRACE_LIMIT//2-1)+b"\n"+b"\r")=={"error_code":"TRACE_SIZE_LIMIT","outcome":"REJECT","record_index":3}
boundary_vectors={"production_limit":TRACE_LIMIT,"small_seam_vectors":[
{"accepted_prefix_b64":base64.b64encode(b"ab").decode(),"limit":2,"over_byte":99,"record_index":1},
{"accepted_prefix_b64":base64.b64encode(b"a").decode(),"limit":1,"over_byte":10,"record_index":1},
{"accepted_prefix_b64":base64.b64encode(b"a\n").decode(),"limit":2,"over_byte":98,"record_index":2},
{"accepted_prefix_b64":base64.b64encode(b"a\nb\ncc").decode(),"limit":7,"over_byte":100,"record_index":3}],"production_vectors":[
{"length":TRACE_LIMIT,"name":"exact-limit-no-lf","prefix_segments":[{"byte":97,"count":TRACE_LIMIT}],"size_gate":"PASS"},
*[{"error_code":"TRACE_SIZE_LIMIT","length":TRACE_LIMIT+1,"name":name,"over_byte":byte,"prefix_segments":[{"byte":97,"count":TRACE_LIMIT}],"record_index":1} for name,byte in [("over-limit-bom-prefix",0xEF),("over-limit-cr",0x0D),("over-limit-invalid-utf8",0xFF),("over-limit-blank-line-byte",0x0A),("over-limit-json-byte",0x7B)]],
{"error_code":"TRACE_SIZE_LIMIT","length":TRACE_LIMIT+1,"name":"over-limit-after-one-lf-at-limit","over_byte":255,"prefix_segments":[{"byte":97,"count":TRACE_LIMIT-1},{"byte":10,"count":1}],"record_index":2},
{"error_code":"TRACE_SIZE_LIMIT","length":TRACE_LIMIT+1,"name":"over-limit-after-two-lfs","over_byte":13,"prefix_segments":[{"byte":97,"count":TRACE_LIMIT//2-1},{"byte":10,"count":1},{"byte":98,"count":TRACE_LIMIT//2-1},{"byte":10,"count":1}],"record_index":3}]}
add("fixtures/errors/record-index-boundaries.json",cjson(boundary_vectors),"trace-construction")

# State-aware live clock/normalization vectors.
add("fixtures/live/normalization-vectors.json",cjson({"vectors":[
    {"name":"boundaries","units_to_tick":[[0,0],[999999999,1],[1000000000,1],[1000000001,2]]},
    {"name":"dwell-rebase","previous_ns":1000000000,"poll_ns":6000000000,"raw_ns":5000000000,"accepted_ns":250000000,"discarded_clamped_ns":4750000000,"after":{"epoch_ns":6000000000,"previous_ns":6000000000,"accepted_elapsed_units":0,"accumulator_units":0,"clamped_ns":0,"clamp_count":0,"buffer":[],"latches":{"fire":False,"left":False,"right":False}}},
    {"name":"stall-clamp","previous_ns":10000000000,"poll_ns":10300000000,"raw_ns":300000000,"accepted_ns":250000000,"accepted_units_delta":30000000000,"clamped_ns_delta":50000000,"assigned_tick":30,"empty_catchup_ticks":[0,29]},
    {"name":"start-target","state":"START","command":{"session_index":0,"tick":-1,"ordinal":0,"kind":"ENTER_DOWN"}},
    {"name":"gameover-target","completed_session":0,"command":{"session_index":1,"tick":-1,"ordinal":0,"kind":"ENTER_DOWN"}},
    {"name":"mixed-poll-first-lifecycle-wins","observed_state":"START","poll":["LEFT_DOWN","ENTER_DOWN","CLOSE"],"output":[{"session_index":0,"tick":-1,"ordinal":0,"kind":"ENTER_DOWN"}]},
    {"name":"repeat-filter","observed_state":"PLAYING","projected":{"left":True},"poll":["LEFT_DOWN_REPEAT","LEFT_UP"],"output":[{"session_index":0,"tick":0,"ordinal":0,"kind":"LEFT_UP"}]},
    {"name":"multiple-exit","observed_state":"PLAYING","poll":["CLOSE","ESC_DOWN"],"output":[{"session_index":0,"tick":0,"ordinal":0,"kind":"CLOSE"}]},
    {"name":"buffered-held-replacement","buffer":["LEFT_DOWN"],"poll":["ESC_DOWN"],"output":[{"session_index":0,"tick":0,"ordinal":0,"kind":"ESC_DOWN"}]},
    {"name":"late-clamp","current_tick":9,"capture_units":1,"assigned_tick":9},
    {"name":"restart-rebase","restart_poll_ns":20000000000,"after":{"epoch_ns":20000000000,"previous_ns":20000000000,"accepted_elapsed_units":0,"accumulator_units":0,"clamped_ns":0,"clamp_count":0,"buffer":[],"latches":{"fire":False,"left":False,"right":False}}},
]}),"hand-derived-state")

# CLI, path, output, and fault matrices.
add("fixtures/cli/valid-matrix.json",cjson({"cases":[
    {"argv":[],"mode":"interactive","gameplay_sink":None,"diagnostic_sink":None},
    {"argv":["--interactive"],"mode":"interactive","gameplay_sink":None,"diagnostic_sink":None},
    {"argv":["--headless","--trace","trace.jsonl","--ticks","0"],"mode":"headless","gameplay_sink":"stdout","diagnostic_sink":None},
    {"argv":["--headless","--trace","trace.jsonl","--ticks","1","--gameplay-output","game.jsonl"],"mode":"headless","gameplay_sink":"file","diagnostic_sink":None},
    {"argv":["--headless","--trace","trace.jsonl","--ticks","1","--diagnostic-summary","diag.jsonl"],"mode":"headless","gameplay_sink":"stdout","diagnostic_sink":"file"},
    {"argv":["--interactive","--gameplay-output","game.jsonl","--diagnostic-summary","-"],"mode":"interactive","gameplay_sink":"file","diagnostic_sink":"stdout"},
    {"argv":["--help"],"status":0,"stdout_fixture":"fixtures/cli/help.txt"},
    {"argv":["--version"],"status":0,"stdout_fixture":"fixtures/cli/version.txt"},
]}),"normative-rfc-bytes")

add("fixtures/cli/rejection-matrix.json",cjson({"cases":[
    {"argv":["--wat"],"code":"CLI_UNKNOWN_OPTION"},
    {"argv":["positional"],"code":"CLI_POSITIONAL_TOKEN"},
    {"argv":["--config"],"code":"CLI_MISSING_VALUE"},
    {"argv":["--interactive","--interactive"],"code":"CLI_DUPLICATE_OPTION"},
    {"argv":["--interactive","--headless"],"code":"CLI_MODE_CONFLICT"},
    {"argv":["--help","--version"],"code":"CLI_HELP_NOT_STANDALONE"},
    {"argv":["--version","--help"],"code":"CLI_VERSION_NOT_STANDALONE"},
    {"argv":["--headless","--ticks","1"],"code":"CLI_HEADLESS_REQUIRES_TRACE"},
    {"argv":["--headless","--trace","t"],"code":"CLI_HEADLESS_REQUIRES_TICKS"},
    {"argv":["--interactive","--trace","t"],"code":"CLI_INTERACTIVE_FORBIDS_TRACE"},
    {"argv":["--interactive","--ticks","1"],"code":"CLI_INTERACTIVE_FORBIDS_TICKS"},
    {"argv":["--headless","--trace","t","--ticks","01"],"code":"CLI_TICKS_INVALID"},
    {"argv":["--headless","--trace","t","--ticks","1","--gameplay-output","-","--diagnostic-summary","-"],"code":"CLI_OUTPUT_STDOUT_CONFLICT"},
    {"argv":["--overwrite"],"code":"CLI_OVERWRITE_WITHOUT_FILE"},
]}),"normative-rfc-bytes")

add("fixtures/output/fault-matrix.json",cjson({"cases":[
    {"fault":"open","code":"OUTPUT_OPEN_FAILED","status":4,"target_unchanged":True,"temp_removed":True},
    {"fault":"write","code":"OUTPUT_WRITE_FAILED","status":4,"target_unchanged":True,"temp_removed":True},
    {"fault":"flush","code":"OUTPUT_FLUSH_FAILED","status":4,"target_unchanged":True,"temp_removed":True},
    {"fault":"fsync","code":"OUTPUT_FSYNC_FAILED","status":4,"target_unchanged":True,"temp_removed":True},
    {"fault":"replace","code":"OUTPUT_REPLACE_FAILED","status":4,"target_unchanged":True,"temp_removed":True},
    {"fault":"broken-pipe-before-first-lf","code":"OUTPUT_BROKEN_PIPE_EMPTY","status":4,"diagnostic_attempted":False},
    {"fault":"broken-pipe-after-first-lf","status":0,"stderr_suppressed":True,"diagnostic_attempted":False},
    {"fault":"backpressure-2s","code":"OUTPUT_BACKPRESSURE_TIMEOUT","status":4,"records_dropped":0},
    {"fault":"diagnostic-after-gameplay-replace","code":"OUTPUT_WRITE_FAILED","status":4,"gameplay_replaced":True,"diagnostic_replaced":False},
    {"fault":"race-created-target-no-overwrite","code":"OUTPUT_REPLACE_FAILED","status":4,"race_target_unchanged":True},
    {"fault":"parent-fsync-einval","status":0,"diagnostic_flag":True},
]}),"fault-injection")

add("fixtures/output/path-matrix.json",cjson({"cases":[
    {"condition":"input-not-regular","code":"PATH_INPUT_NOT_REGULAR"},
    {"condition":"output-parent-missing","code":"PATH_OUTPUT_PARENT_INVALID"},
    {"condition":"output-symlink-device-directory-socket","code":"PATH_OUTPUT_TYPE_INVALID"},
    {"condition":"lexical-or-samefile-input-output","code":"PATH_COLLISION"},
    {"condition":"existing-target-without-overwrite","code":"PATH_TARGET_EXISTS"},
]}),"fault-injection")

add("fixtures/errors/closed-enums.json",cjson({
    "exception_class":["CLI_ERROR","CONFIG_ERROR","TRACE_ERROR","LIFECYCLE_ERROR","SCHEMA_ERROR","CANDIDATE_ERROR","OUTPUT_ERROR","INVARIANT_ERROR","INTERNAL_ERROR"],
    "stage":["CLI_PARSE","PATH_VALIDATE","RESOURCE_VALIDATE","TRACE_VALIDATE","INITIALIZE","SIMULATE","GAMEPLAY_WRITE","DIAGNOSTIC_WRITE","FINALIZE"],
    "exit_status":{"clean":0,"internal":1,"validation":2,"candidate":3,"output":4},
}),"normative-rfc-bytes")

# Canonical fixture manifest.
rows = []
seen_digests = set()
for path in sorted(fixtures):
    digest = declared_digests.get(path) or sha(fixtures[path])
    assert digest not in seen_digests, (path, digest)
    seen_digests.add(digest)
    rows.append({
        "derivation_method": methods[path],
        "independent_reviewer": REVIEWER,
        "path": path,
        "reviewed_at": REVIEWED_AT,
        "sha256": digest,
    })
manifest_raw = cjson({"fixtures": rows, "schema_version": 1})
result = {
    "fixture_count": len(rows),
    "fixture_manifest_bytes": len(manifest_raw),
    "fixture_manifest_sha256": sha(manifest_raw),
    "manifest_b64": base64.b64encode(manifest_raw).decode(),
    "materialized_fixture_bytes": sum(len(x) for x in fixtures.values() if x is not None),
    "oracle_generator_sha256": sha(open(__file__, "rb").read()),
    "rows": rows,
    "selected_digests": {p:(declared_digests.get(p) or sha(fixtures[p])) for p in sorted(fixtures)},
}
print(json.dumps(result, ensure_ascii=False, separators=(",", ":"), sort_keys=True))
```



