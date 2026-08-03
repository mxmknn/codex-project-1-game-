---
depth: tactical
id: EVID-032
kind: evidence
links:
- target: RFC-001
  relation: informs
status: draft
title: Phase-0 independent oracle pack and deterministic freeze blocker
---

# EVID-032: Phase-0 Independent Oracle Pack and Deterministic Freeze Blocker

## Structured Fields

evidence_type: independent_oracle
verdict: contradicts
congruence_level: 3
confidence: 0.99
parent_id: RFC-001

## Evidence Identity

reviewer_identity: phase0-oracle/20260802-a
reviewer_role: independent ForgePlan Role B pre-Green oracle author
generator_identity: independent-oracle
analysis_mode: independent_exact_integer_rational_and_byte_derivation
target_artifact_id: RFC-001
target_artifact_status: active
target_artifact_depth: standard
target_updated_at: 2026-08-02T09:39:52.376905+00:00
parent_prd_id: PRD-001
parent_prd_status: active
parent_prd_updated_at: 2026-08-01T22:32:40.828745+00:00
review_verdict: BLOCKER
selected_hypothesis: Hypothesis 2 — the numeric and lifecycle core is reproducible, but the complete Phase-0 freeze is underdetermined

## Measurement and Provenance

This is Phase-0 Red-only oracle work. Direct reads covered all 760 lines of the active RFC projection, all 468 lines of the active PRD projection, `AGENTS.md`, and `.codex/agents/forgeplan-evidence-gatherer.toml`. `forgeplan health` was inspected first. No source, test, schema, fixture, resource, target, prior Evidence, score, phase, pipeline, activation, or build-unlock mutation was performed.

Independent calculations used only inline, non-persisted standard-library Python programs. They imported no candidate or project implementation. Environment provenance was `Python 3.14.3`, `forgeplan 0.33.0`, macOS host, run on 2026-08-02 Europe/Moscow. Commands were of the form `python3 - <<'PY' ... PY`, using `fractions.Fraction`, `json.dumps(..., ensure_ascii=False, separators=(',', ':'), sort_keys=True)`, and `hashlib.sha256`. `forgeplan reason RFC-001` was attempted and returned `LLM not configured`; no configuration was changed. Manual ADI below is therefore authoritative for this Evidence.

All SHA-256 values below are lowercase over the exact displayed or algorithmically defined bytes. Every canonical JSON/JSONL byte definition is UTF-8 without BOM, has no insignificant whitespace, and ends in exactly one LF.

## Finding 1 — Exact PCG oracle

The independent implementation used the RFC transition literally:

```text
NEXT(state): old=state; state=(old*6364136223846793005+1442695040888963407) mod 2^64;
x=(((old>>18) xor old)>>27)&0xffffffff; rot=(old>>59)&31;
out=((x>>rot)|(x<<((-rot)&31)))&0xffffffff
INIT(seed): state=0; NEXT discard; state=(state+seed) mod 2^64; NEXT discard
```

The initialization state and first six gameplay outputs are:

| session seed | expanded state | first six `next_u32` outputs |
|---:|---:|---|
| 0 | 1876011003808476466 | 3894649422, 2055130073, 2315086854, 2925816488, 3443325253, 1644475139 |
| 1 | 8240147227655269471 | 1412771199, 1791099446, 124312908, 1968572995, 1080415314, 2578637408 |
| 1981 (session 0) | 10103668100681665643 | 963625845, 3168194700, 593465268, 3670003067, 582132363, 3349540303 |
| 1982 (restart/session 1) | 16467804324528458648 | 314299481, 95407894, 1186187631, 1147619679, 3948088363, 3020422591 |
| 18446744073709551615 | 13958618853671235077 | 3643879478, 3444271506, 2072954526, 2577256464, 1548663211, 3076993113 |

Rejection vector: seed 4 expands to state 8885811825486096870. For `bounded(2147483649)`, threshold is 2147483647. Raw 78042152 is rejected and advances state to 4356347164137437373; raw 3239916909 is accepted and advances state to 10576634203447049608; result is 1092433260. This proves rejected raw values are consumed.

Synthetic accepted endpoint vectors, valid independently of PRNG state, are: `[384,480]`, `n=97`, threshold 35, raw 97 -> 384 and raw 96 -> 480; `[160,640]`, `n=481`, threshold 451, raw 481 -> 160 and raw 480 -> 640; `[1200,1920]`, `n=721`, threshold 578, raw 721 -> 1200 and raw 720 -> 1920. For `n=2^32`, threshold is 0 and the returned value is the raw uint32.

## Finding 2 — Q16, rounding, multiply, and collision boundary oracle

`round_half_away(num,den)` produced: `(1,2)->1`, `(3,2)->2`, `(-1,2)->-1`, `(-3,2)->-2`, `(1,3)->0`, `(-1,3)->0`, `(0,7)->0`. Decimal-to-Q16 uses the exact decimal rational multiplied by 65536: `399.999 -> 26214334`, `400 -> 26214400`, `-0.00001 -> -1`, `0.00000762939453125 -> 1`, `3 -> 196608`, `6 -> 393216`, `12 -> 786432`, `24 -> 1572864`, `42 -> 2752512`, and `552 -> 36175872`.

Per-tick conversions are `520 px/s -> 283989`, `90 px/s -> 49152`, `220 px/s -> 120149`, and `220 px/s^2 -> 1001`. Q1.30 multiply is `round_half_away(component_q30*magnitude_q16,2^30)`. Direction/origin/projectile vectors are:

| angle | Q1.30 pair | 42 px origin Q16 | projectile velocity Q16 |
|---:|---|---|---|
| -165 | [-1037154959,-277904834] | [-2658722,-712403] | [-274312,-73502] |
| -90 | [0,-1073741824] | [0,-2752512] | [0,-283989] |
| -15 | [1037154959,-277904834] | [2658722,-712403] | [274312,-73502] |

Inclusive collision boundary vectors: cannon left edge is 24379392 Q and projectile radius is 196608 Q; a circle center at x=24182784 with aligned y touches, while x=24182783 misses by one Q. Projectile+bomb summed radius is 589824 Q; distance-squared 347892350976 touches, while 347893530625 misses by one Q. A 24 px body crosses ground when prior center is at most 35389439 Q and current center is 35389440 Q. Landing centers 26214334 and 26214400 select Left and Right respectively.

## Finding 3 — Complete reproducible direction-table oracle

The following is the complete derivation; it defines all 151 pairs without relying on a trig library or candidate implementation:

```python
from fractions import Fraction as F
import hashlib, json
P=int('31415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679')
D=10**100; S=2**30
def rha(q):
    n,d=q.numerator,q.denominator; sign=-1 if n<0 else 1; a=abs(n)
    return sign*(a//d + (2*(a%d)>=d))
def pair(degree):
    x=F(degree*P,180*D); x2=x*x; sin_term=x; cos_term=F(1); sin=F(0); cos=F(0)
    for k in range(80):
        sin += sin_term; cos += cos_term
        sin_term *= -x2/F((2*k+2)*(2*k+3))
        cos_term *= -x2/F((2*k+1)*(2*k+2))
    return [rha(cos*S),rha(sin*S)]
table={str(d):pair(d) for d in range(-165,-14)}
raw=(json.dumps(table,ensure_ascii=False,separators=(',',':'),sort_keys=True)+'\n').encode('utf-8')
assert len(table)==151 and len(raw)==4561
assert hashlib.sha256(raw).hexdigest()=='215db132f1ff91312085a5a7c0d8116b43730213e8399a72ad13779d183f95a6'
```

Representative pairs are `-165=[-1037154959,-277904834]`, `-164=[-1032146887,-295963357]`, `-135=[-759250125,-759250125]`, `-120=[-536870912,-929887697]`, `-91=[-18739379,-1073578288]`, `-90=[0,-1073741824]`, `-89=[18739379,-1073578288]`, `-60=[536870912,-929887697]`, `-45=[759250125,-759250125]`, `-27=[956710970,-487468587]`, `-16=[1032146887,-295963357]`, `-15=[1037154959,-277904834]`. The maximum squared-magnitude error is 1176729507 and is attained symmetrically at both -153 and -27; the RFC statement that it is attained at -27 is true but not exclusive.

Canonical bytes are precisely the UTF-8 result of the displayed encoder: one object, lexicographic string keys, compact separators, integer arrays, and one LF. Expected length and SHA-256 are 4561 and `215db132f1ff91312085a5a7c0d8116b43730213e8399a72ad13779d183f95a6`.

## Finding 4 — Exact lowercase child-release-denied JSONL bytes

Each block is exactly one LF-terminated record:

```jsonl
{"v":1,"tick":321,"phase":3,"ordinal":0,"type":"child_release_denied","entity_seq":null,"target_seq":null,"payload":{"attempt_tick":321,"child_type":"parachutist","parent_seq":7,"reason":"subtype_cap","session_index":0}}
```

Length 221, SHA-256 `c666f310255bc201cf5269ea81a5fba50cc9928dbf50cad6ea2c46e94055389c`.

```jsonl
{"v":1,"tick":321,"phase":3,"ordinal":0,"type":"child_release_denied","entity_seq":null,"target_seq":null,"payload":{"attempt_tick":321,"child_type":"parachutist","parent_seq":7,"reason":"global_cap","session_index":0}}
```

Length 220, SHA-256 `410d2e62e16f3c20dd25da9a432d768b861f64ae6087beead0ddaddad6f00a03`.

```jsonl
{"v":1,"tick":321,"phase":3,"ordinal":0,"type":"child_release_denied","entity_seq":null,"target_seq":null,"payload":{"attempt_tick":321,"child_type":"bomb","parent_seq":8,"reason":"subtype_cap","session_index":0}}
```

Length 214, SHA-256 `21fc54966caba14b727812dac0d92391fa17a9073066607a5df5fff6ed1e0669`.

```jsonl
{"v":1,"tick":321,"phase":3,"ordinal":0,"type":"child_release_denied","entity_seq":null,"target_seq":null,"payload":{"attempt_tick":321,"child_type":"bomb","parent_seq":8,"reason":"global_cap","session_index":0}}
```

Length 213, SHA-256 `0e14aa0d0702031df5b7984c7798ef3565597cbd674fc3cde20e1f8653461b49`.

## Finding 5 — Exact control and difficulty golden bytes

The following streams use the RFC envelope order and lexicographically ordered payload/snapshot objects. ESC and CLOSE produce identical gameplay bytes because command origin is not serialized.

### START Enter

Length 839, SHA-256 `4a9a8ef7355abc4dac5e210bac74b9e771154ad875abf6efb20ce20b5e9e5828`:

```jsonl
{"v":1,"tick":-1,"phase":0,"ordinal":0,"type":"state_transition","entity_seq":null,"target_seq":null,"payload":{"cause":null,"from":"START","session_index":0,"to":"PLAYING"}}
{"v":1,"tick":-1,"phase":0,"ordinal":1,"type":"snapshot","entity_seq":null,"target_seq":null,"payload":{"app_state":"PLAYING","cannon_angle_deg":-90,"denial_counters":{"bomb_subtype_denied":0,"bomber_subtype_denied":0,"global_cap_denied":0,"helicopter_subtype_denied":0,"parachutist_subtype_denied":0,"projectile_subtype_denied":0},"difficulty":0,"entities":[],"input_state":{"fire":false,"left":false,"right":false},"left_count":0,"next_entity_seq":0,"next_fire_tick":0,"pending_releases":[],"right_count":0,"rng_state":10103668100681665643,"score":0,"session_index":0,"spawn_deadlines":{"bomber_tick":1440,"helicopter_tick":120},"terminal_cause":null,"tick":0}}
```

### START exit

Length 815, SHA-256 `94a43f813552c59343c6ee171e02e504a9537616e76660d706aaf10cb262d1c4`:

```jsonl
{"v":1,"tick":-1,"phase":0,"ordinal":0,"type":"state_transition","entity_seq":null,"target_seq":null,"payload":{"cause":null,"from":"START","session_index":0,"to":"EXIT"}}
{"v":1,"tick":-1,"phase":0,"ordinal":1,"type":"snapshot","entity_seq":null,"target_seq":null,"payload":{"app_state":"EXIT","cannon_angle_deg":-90,"denial_counters":{"bomb_subtype_denied":0,"bomber_subtype_denied":0,"global_cap_denied":0,"helicopter_subtype_denied":0,"parachutist_subtype_denied":0,"projectile_subtype_denied":0},"difficulty":0,"entities":[],"input_state":{"fire":false,"left":false,"right":false},"left_count":0,"next_entity_seq":0,"next_fire_tick":0,"pending_releases":[],"right_count":0,"rng_state":0,"score":0,"session_index":0,"spawn_deadlines":{"bomber_tick":1440,"helicopter_tick":120},"terminal_cause":null,"tick":-1}}
```

### PLAYING exit at reset tick 0

Length 833, SHA-256 `8a150434cf6b9dcb19e69dc4dcb2106f4f0362cecc41597096395e6d2721ec96`:

```jsonl
{"v":1,"tick":0,"phase":0,"ordinal":0,"type":"state_transition","entity_seq":null,"target_seq":null,"payload":{"cause":null,"from":"PLAYING","session_index":0,"to":"EXIT"}}
{"v":1,"tick":0,"phase":0,"ordinal":1,"type":"snapshot","entity_seq":null,"target_seq":null,"payload":{"app_state":"EXIT","cannon_angle_deg":-90,"denial_counters":{"bomb_subtype_denied":0,"bomber_subtype_denied":0,"global_cap_denied":0,"helicopter_subtype_denied":0,"parachutist_subtype_denied":0,"projectile_subtype_denied":0},"difficulty":0,"entities":[],"input_state":{"fire":false,"left":false,"right":false},"left_count":0,"next_entity_seq":0,"next_fire_tick":0,"pending_releases":[],"right_count":0,"rng_state":10103668100681665643,"score":0,"session_index":0,"spawn_deadlines":{"bomber_tick":1440,"helicopter_tick":120},"terminal_cause":null,"tick":0}}
```

### GAME_OVER exit from constructed retained state G0

G0 is session 0, next tick 7201, difficulty 1, score 50, Left 6, Right 2, next sequence 9, next fire 22, deadlines 7440/8640, terminal cause LEFT_OVERRUN, no live/pending entities, and seed-1981 state. Length 853, SHA-256 `b435da76b034437c670d96bab3ef539097bf75a28650cc5da72ce08895803e8f`:

```jsonl
{"v":1,"tick":-1,"phase":0,"ordinal":0,"type":"state_transition","entity_seq":null,"target_seq":null,"payload":{"cause":null,"from":"GAME_OVER","session_index":0,"to":"EXIT"}}
{"v":1,"tick":-1,"phase":0,"ordinal":1,"type":"snapshot","entity_seq":null,"target_seq":null,"payload":{"app_state":"EXIT","cannon_angle_deg":-90,"denial_counters":{"bomb_subtype_denied":0,"bomber_subtype_denied":0,"global_cap_denied":0,"helicopter_subtype_denied":0,"parachutist_subtype_denied":0,"projectile_subtype_denied":0},"difficulty":1,"entities":[],"input_state":{"fire":false,"left":false,"right":false},"left_count":6,"next_entity_seq":9,"next_fire_tick":22,"pending_releases":[],"right_count":2,"rng_state":10103668100681665643,"score":50,"session_index":0,"spawn_deadlines":{"bomber_tick":8640,"helicopter_tick":7440},"terminal_cause":"LEFT_OVERRUN","tick":7201}}
```

### GAME_OVER restart from G0

Length 843, SHA-256 `9eea4e58682c9df408cd2b5d7f0382389edb66ad19f7b3ecdf61b111dfaeb8e1`:

```jsonl
{"v":1,"tick":-1,"phase":0,"ordinal":0,"type":"state_transition","entity_seq":null,"target_seq":null,"payload":{"cause":null,"from":"GAME_OVER","session_index":1,"to":"PLAYING"}}
{"v":1,"tick":-1,"phase":0,"ordinal":1,"type":"snapshot","entity_seq":null,"target_seq":null,"payload":{"app_state":"PLAYING","cannon_angle_deg":-90,"denial_counters":{"bomb_subtype_denied":0,"bomber_subtype_denied":0,"global_cap_denied":0,"helicopter_subtype_denied":0,"parachutist_subtype_denied":0,"projectile_subtype_denied":0},"difficulty":0,"entities":[],"input_state":{"fire":false,"left":false,"right":false},"left_count":0,"next_entity_seq":0,"next_fire_tick":0,"pending_releases":[],"right_count":0,"rng_state":16467804324528458648,"score":0,"session_index":1,"spawn_deadlines":{"bomber_tick":1440,"helicopter_tick":120},"terminal_cause":null,"tick":0}}
```

Calling `advance` on any EXIT state must raise LifecycleError atomically and emit the empty byte stream, whose SHA-256 is `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

### Difficulty tick 7199 constructed-state fixture

The supplied PLAYING state has tick 7199, difficulty 0, no entities/pending releases, deadlines 9000/10000, and seed-1981 state. It emits no difficulty event. Length 672, SHA-256 `c9043c42222c4706638267900afa2ef0716254645f3d22e0b5ca9fd8b60debd0`:

```jsonl
{"v":1,"tick":7199,"phase":10,"ordinal":0,"type":"snapshot","entity_seq":null,"target_seq":null,"payload":{"app_state":"PLAYING","cannon_angle_deg":-90,"denial_counters":{"bomb_subtype_denied":0,"bomber_subtype_denied":0,"global_cap_denied":0,"helicopter_subtype_denied":0,"parachutist_subtype_denied":0,"projectile_subtype_denied":0},"difficulty":0,"entities":[],"input_state":{"fire":false,"left":false,"right":false},"left_count":0,"next_entity_seq":0,"next_fire_tick":0,"pending_releases":[],"right_count":0,"rng_state":10103668100681665643,"score":0,"session_index":0,"spawn_deadlines":{"bomber_tick":10000,"helicopter_tick":9000},"terminal_cause":null,"tick":7200}}
```

### Difficulty tick 7200 constructed-state fixture

Length 824, SHA-256 `55f3eaf3debf5c6afb7a5d90af402dfbde7f70ad066a9d8ed45663c8a1ccfe31`:

```jsonl
{"v":1,"tick":7200,"phase":2,"ordinal":0,"type":"difficulty_changed","entity_seq":null,"target_seq":null,"payload":{"from":0,"session_index":0,"to":1}}
{"v":1,"tick":7200,"phase":10,"ordinal":1,"type":"snapshot","entity_seq":null,"target_seq":null,"payload":{"app_state":"PLAYING","cannon_angle_deg":-90,"denial_counters":{"bomb_subtype_denied":0,"bomber_subtype_denied":0,"global_cap_denied":0,"helicopter_subtype_denied":0,"parachutist_subtype_denied":0,"projectile_subtype_denied":0},"difficulty":1,"entities":[],"input_state":{"fire":false,"left":false,"right":false},"left_count":0,"next_entity_seq":0,"next_fire_tick":0,"pending_releases":[],"right_count":0,"rng_state":10103668100681665643,"score":0,"session_index":0,"spawn_deadlines":{"bomber_tick":10000,"helicopter_tick":9000},"terminal_cause":null,"tick":7201}}
```

## Finding 6 — Trace ordering and rejection oracle

The accepted equal-tick fixture is 570 bytes, SHA-256 `b431124bbe7390a08746fb0b92692bdc1c58c6a34b2b5971d3b93bfced65fd83`:

```jsonl
{"v":1,"type":"trace_header","trace_id":"equal-tick-v1","session_count":1}
{"v":1,"type":"command","session_index":0,"tick":-1,"ordinal":0,"kind":"ENTER_DOWN"}
{"v":1,"type":"command","session_index":0,"tick":0,"ordinal":0,"kind":"LEFT_DOWN"}
{"v":1,"type":"command","session_index":0,"tick":0,"ordinal":1,"kind":"FIRE_DOWN"}
{"v":1,"type":"command","session_index":0,"tick":1,"ordinal":0,"kind":"LEFT_UP"}
{"v":1,"type":"command","session_index":0,"tick":1,"ordinal":1,"kind":"FIRE_UP"}
{"v":1,"type":"command","session_index":0,"tick":2,"ordinal":0,"kind":"ESC_DOWN"}
```

It demonstrates global address order, -1 before nonnegative ticks, stable same-address ordinals, and held-latch legality. Additional exact rejection vectors are:

| fixture construction | bytes | SHA-256 | required rejection |
|---|---:|---|---|
| RFC START-exit ESC trace with header `session_count` changed 0->1 | 162 | `fe403a6ec846a681cfd48ea635085e79f66e6953365df84d49e4112b12ed79d0` | record 1, `TRACE_SESSION_COUNT_MISMATCH`, before gameplay |
| canonical `ordinal-gap-v1`: Enter record then tick-0 FIRE_DOWN ordinal 1 without 0 | 244 | `9ad0cd4f4da11da6fa2a3b91e8f54a8ed757a7c29c62725d305c24f37a794271` | record 3, ordinal gap, before gameplay |
| canonical `out-of-order-v1`: Enter, tick-1 FIRE_DOWN, then tick-0 LEFT_DOWN | 328 | `7a2d5aecfa01409c72c1c6172313409e8f3790eb5d421228c718a3adb0a724f7` | record 4, out of order, before gameplay |
| canonical `mixed-exit-v1`: Enter, then tick-0 ESC ordinal 0 plus CLOSE ordinal 1 | 321 | `95e9c72c4e52f96048ade4fa71d066a281d30caea891913cf7187a9d65fecbf7` | record 4 or whole address atomically, multiple lifecycle actions, before gameplay |
| accepted START-exit ESC bytes converted from LF to CRLF | 164 | `21cc4ec2325e67385abf9f678c105805a1007f11e6db3e0b7236df5aa771d489` | CRLF rejection before gameplay |

The accepted START-exit ESC trace itself is 162 bytes, SHA-256 `ce6a6e8b291b50d5fc663b8f3a37bc87d26104634c8dba0bdc2f82bcb8690788`.

## Finding 7 — Schema and fixture-manifest constraints, and the blocker

The RFC deterministically constrains semantic schemas as follows: config top-level keys and all leaves are exhaustive; trace is a discriminated header/command JSONL union with fixed envelope orders and lifecycle rules; event envelope and event payload vocabulary are exhaustive; snapshot keys, nested keys, entity unions, release-status nullability, numeric domains, sorting, and canonical encoding rules are exhaustive. A valid fixture manifest must carry a schema version, contain individually named fixture paths sorted by path, and bind for each path its lowercase SHA-256, derivation method, independent reviewer, and reviewed timestamp. It must cover every family enumerated in the Oracle freeze gate and may contain no placeholder, implementation-derived expected value, wildcard assertion, or semantic-only comparison.

However, RFC-001 also requires exact raw bytes and SHA-256 for `config-v1`, `trace-v1`, `events-v1`, `snapshot-v1`, the fixture manifest, CLI help, and sanitized rejection fixtures without uniquely specifying those bytes:

1. No raw JSON Schema documents are present. Semantically equivalent schemas may differ in `$schema` URI, `$id`, `title`, definitions/ref layout, keyword order, descriptions, integer bounds, and canonical key order while validating the same instances. Their exact bytes and digests cannot be independently deduced.
2. The fixture manifest lacks an exact top-level object shape, exhaustive key list/order, row shape, schema-version field name/value/location, path grammar, timestamp grammar, and canonical encoding declaration. Its exact bytes and digest cannot be independently deduced.
3. The stderr shape names five keys, but the closed enum values for `exception_class`, `stage`, and nearly every `error_code` are absent. Only `TRACE_SESSION_COUNT_MISMATCH` is frozen. Exact rejection JSONL bytes therefore cannot be derived for ordinal, ordering, CRLF, duplicate-key, lifecycle-mix, CLI, path, output, and other mandated fixtures.
4. Help output is required to be exact and independently frozen, but only the CLI grammar is supplied. Whitespace, option ordering, descriptions, metavar spelling, wrapping, and program-prefix bytes are not fixed.
5. The fixture-manifest coverage list requires full replay and every event/control/rejection family, while this pre-Green Evidence can calculate representative exact streams only where all initial-state and event values are specified. It cannot invent missing schema/error/help bytes without becoming the design authority the independent oracle is meant to constrain.

Under the task rule “if any RFC rule prevents independent deterministic calculation, verdict BLOCKER,” these omissions contradict H5, the Oracle freeze gate, the Phase-0 completion criterion, and the assertion that no coder-choice schema/protocol semantics remain. The reproducible constants above are valid partial oracle material, but they cannot truthfully unlock Green.

Required remediation is a governed RFC revision that freezes: (a) exact raw schema documents or one fully deterministic schema generator with version and expected digests; (b) exact fixture-manifest schema and canonical bytes rules; (c) exhaustive sanitized `error_code`, `exception_class`, and `stage` enums plus record-index policy for each rejection; and (d) exact help bytes or a fully deterministic generator. A fresh independent oracle must then derive the complete pack against the new RFC revision.

## Abduction — Competing Explanations

### Hypothesis 1 — The current RFC fully determines the complete Phase-0 oracle pack

Evidence: PCG, fixed arithmetic, direction derivation, canonical gameplay envelopes, snapshots, lifecycle transitions, and difficulty boundaries are unusually exact. Findings 1–6 independently reproduce many declared and newly calculated constants.

Falsification: require every mandated pre-Green raw byte and digest to have exactly one result using only RFC-001 and active PRD-001, without candidate output or oracle-author design choices.

Deduction: this fails on raw schema documents, fixture-manifest bytes, most sanitized error enums, and help bytes. Hypothesis 1 is falsified.

### Hypothesis 2 — The numeric and lifecycle core is reproducible, but the complete Phase-0 freeze is underdetermined

Evidence: all PCG, bounded rejection, Q, direction, lowercase denial, selected lifecycle, difficulty, and trace-order calculations are reproducible and internally congruent. The missing items are byte-level artifacts expressly required by the same RFC, and multiple inequivalent byte streams satisfy its semantic prose.

Falsification: produce an RFC clause that selects one exact byte sequence or deterministic generator for each missing family.

Deduction: no such clause or existing canonical resource exists in the repository. Hypothesis 2 survives falsification and is selected.

### Hypothesis 3 — An independent oracle may choose any semantically valid schema/error/help representation

Evidence: an oracle author could draft JSON Schemas, invent enum names, choose manifest layout, and format help text before implementation.

Falsification: compare that act to RFC H5 and the ban on fixture-author/coder discretion.

Deduction: those choices are architecture/protocol decisions, not measurements. Different independent reviewers could produce different bytes and digests, defeating a canonical oracle. Hypothesis 3 is falsified.

### Hypothesis 4 — The missing bytes can be deferred until implementation and extracted from candidate output

Evidence: candidate code could emit schemas, errors, help, and fixtures mechanically.

Falsification: compare timing and authorship to the pre-Green rule and `generator_identity: independent-oracle` requirement.

Deduction: implementation-derived expected values are expressly inadmissible and self-confirming. Hypothesis 4 is falsified.

## Induction — Selection and Verdict

Hypothesis 2 best explains the evidence. RFC-001 at exactly `2026-08-02T09:39:52.376905+00:00` receives `BLOCKER / contradicts`, confidence 0.99, congruence level 3. Its deterministic numeric/gameplay core is strongly supported, but its complete Phase-0 oracle-freeze and no-coder-choice claims are contradicted by missing byte-authority definitions.

Any RFC revision invalidates this verdict and every derived fixture as gate evidence until a fresh independent Role B review rebinds them.

## Trade-offs

- Freezing raw schemas, manifest shape, error enums, and help bytes increases RFC size and review cost, but prevents the implementation or fixture author from selecting its own oracle.
- Retaining exact JSONL bytes makes compatibility brittle across intentional protocol revisions, but explicit schema/version changes are safer than silent normalization.
- The exact-rational direction generator is computationally heavier than host trig, but is precomputed and eliminates runtime/platform drift.
- Constructed-state lifecycle and difficulty fixtures isolate semantics cleanly, but complete replay fixtures still require all missing protocol artifacts to be governed first.
- Blocking Green delays implementation, but preserves the RFC’s own independence rule and avoids locking arbitrary schema/error/help choices into coder-generated goldens.

## Interpretation

This tactical draft Evidence informs RFC-001 only. It is not a Guardian decision, score, activation, phase transition, source/test authorization, pipeline mutation, build unlock, empirical candidate certification, or release approval. It leaves all artifacts except EVID-032 unchanged and requests activation only through the orchestrator.

## Congruence Level Justification

Congruence level 3 is warranted because the review read the exact full active RFC and PRD, operating contract and Role B template; independently recalculated PCG initialization/output/rejection, numeric conversion/multiply/collision boundaries, every direction pair and digest, lowercase denial bytes, lifecycle controls, difficulty boundaries, and trace ordering/rejection bytes; and tested the complete pre-Green manifest requirement for deterministic byte authority. The blocker is direct, reproducible, and revision-bound rather than inferred from implementation behavior.


