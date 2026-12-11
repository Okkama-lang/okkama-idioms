# OI-007: Deferred Computation and Memoization, candidate examples

[OI-007](../../../idioms/OI-007.md) separates two decisions: when a computation should happen, and whether its result is worth retaining. The compiler decides eligibility for `once let`; a developer must decide whether its cost, stability, reuse and retention justify it.

| ID | Scenario | Decision to look for |
|---|---|---|
| EX-0035 | [Deferred behavioral computation](deferred-behavioral-computation/EX-0035.md) | Check nonemptiness at construction; delay a result that some paths never need. |
| EX-0036 | [Memoized collection reduction](memoized-collection-reduction/EX-0036.md) | Reuse the stable result of a collection reduction when independent consumers use the same object. |
| EX-0037 | [Repeated computation in loops](repeated-computation-in-loops/EX-0037.md) | Use a local binding for one operation; consider object-level memoization if reuse crosses operations. |
| EX-0038 | [Unnecessary memoization](unnecessary-memoization/EX-0038.md) | Don't retain trivial or single-use results by default; retention may outlive the request. |
| EX-0039 | [Parameter-dependent computation](parameter-dependent-computation/EX-0039.md) | Retain the stable search structure, never an answer specific to the query. |
| EX-0040 | [External state and effects](external-state-and-effects/EX-0040.md) | Acquire changing values normally; process immutable snapshots separately. |
| EX-0041 | [Successor memoization](successor-memoization/EX-0041.md) | The previous value and its successor answer for their own states. |
| EX-0042 | [Invariants before laziness](invariants-before-laziness/EX-0042.md) | Observe a construction failure at construction, not at first use. |
| EX-0043 | [Computational strategy independence](computational-strategy-independence/EX-0043.md) | Compile one shared consumer against eager, deferred and memoized implementations. |

Use the source to see where work is performed. The fixed functional oracles show public results, rejection timing and result preservation; they neither count evaluations nor measure performance. A heuristic such as a traversal inside a loop does not make memoization mandatory. Caching changing external data with freshness and invalidation is a different contract; object immutability alone is not proof of a collaborator's stability.

See `once let` in the language reference for [0.7.4](https://github.com/Okkama-lang/okkama/blob/v0.7.4/docs/agents/language.md#38-once-let) and [0.7.5](https://github.com/Okkama-lang/okkama/blob/v0.7.5/docs/agents/language.md#38-once-let): top-level action scope, stable allowed inputs, no action parameters or prohibited effects, retry on throw, and separate memoization for a successor. The retry rule is cited here, not independently observed by these oracles.

## Reproduce

Use an official macOS arm64 [0.7.4](https://github.com/Okkama-lang/okkama/releases/tag/v0.7.4) or [0.7.5](https://github.com/Okkama-lang/okkama/releases/tag/v0.7.5) archive; set `KIT` to its extracted directory. Archive SHA-256:

- 0.7.4: `95fad5cdcf105c56abc21c24b19e2ee6398d95af44690a179bf06b33afa69324`
- 0.7.5: `3d1174ed2f3d3c75942ce7cfc441de65d172fa3f64b1609f94dfc2007f5bbc5e`

```sh
python3 tools/check-deferred-computation.py \
  --okkama "$KIT/bin/okkama" --sparrow "$KIT/bin/sparrow" \
  --stdlib "$KIT/lib/okkama/std"
python3 tools/validate.py
python3 -m unittest discover -s validation -v
```

Use `--case EX-0043` (repeatable) to select examples. The [replay manifest](replay.json) lists the source sets and fixed expected outputs independently of execution. The checker runs source checks, builds, Sparrow bytecode checks, exact stdout in JIT/interpreter, and separate semantic rejections. It hashes the one physical EX-0043 consumer before replay and rechecks it after each variant.

All examples remain proposed candidates. Canonical classification requires a pinned Okkama 0.8 toolchain and stdlib, replay, review on that revision, and author acceptance. See [verification and independent review](REVIEW.md).
