# OI-014: Semantic State Evolution, candidate examples

[OI-014](../../../idioms/OI-014.md) asks what happened to an object, not which fields were changed. A successor evolves the same semantic abstraction. An ordinary action may construct another value of the same type or produce a different abstraction. Neither immutable field staging nor formal result use makes a transition meaningful.

| ID | Scenario | Decision to look for |
| --- | --- | --- |
| EX-0064 | [Semantic continuity](semantic-continuity/EX-0064.md) | Extend the same quotation, issue a separate quotation, or produce a document; the result type alone does not select the mechanism. |
| EX-0065 | [Immutable setter refactoring](immutable-setter-refactoring/EX-0065.md) | A valid destination is not necessarily a valid transition. A meaningful operation may still update just one field. |
| EX-0066 | [Semantically complete evolution](semantically-complete-evolution/EX-0066.md) | Move the legitimate operation as a whole; separately valid field changes can be the wrong contract or introduce an unwanted intermediate. |
| EX-0067 | [Predecessor state semantics](predecessor-state-semantics/EX-0067.md) | Compute proposed values explicitly. After staging replacements, receiver reads still observe the predecessor. |
| EX-0068 | [Object state versus external state](object-state-versus-external-state/EX-0068.md) | A connector can change its external resource without evolving its own configuration. |
| EX-0069 | [Meaningful successor consumption](meaningful-successor-consumption/EX-0069.md) | A printed or otherwise used successor can still be lost from the intended sequence. |
| EX-0070 | [Sequential and alternative evolution](sequential-and-alternative-evolution/EX-0070.md) | Keep the common predecessor for independent alternatives; rebind or chain from the chosen current value for a sequence. |
| EX-0071 | [Evolution failure and external effects](evolution-failure-and-external-effects/EX-0071.md) | A failed successor produces no new receiver value. An effect that already reached a collaborator can remain observable. |

## How to review an evolution

1. Identify the domain operation and what changes: this receiver, a different domain value, an external resource, or a combination. A pure computation or memoized representation does not itself call for a successor.
2. Separate the construction invariant from the transition rule and from external conditions. A successor must preserve its receiver's intrinsic invariants; the action should own the valid transition, not require consumers to coordinate private fields. Combine replacements when they express one operation, not because several fields are involved.
3. Keep predecessor reads intentional and derive proposed values before using them. Preserve any appropriate role boundary when replacing an evolved collaborator.
4. Inspect where the result goes. Compiler acceptance shows that it was consumed in a supported form, not that the application continued from it. An older value is wrong for a dependency on the new state and right when branching from a common baseline.
5. Trace order and failure across effects. No successor does not mean no effect, and neither immutability nor rebinding provides rollback, safe retries, or transactionality for external resources.

EX-0065 and EX-0066 contrast transition authority and operation granularity; EX-0067 explains how to compute a complete change without reading staged assignments as mutable fields. EX-0068 separates the receiver from its resource; EX-0071 uses that separation to observe the effect of a failure. EX-0069 and EX-0070 deliberately contrast stale continuation with valid branching. See [OI-013's collaborator examples](../minimal-behavioral-contracts/README.md) for role narrowing through immutable composition; no separate decorator methodology is needed.

See the [0.7.4 reference](https://github.com/Okkama-lang/okkama/blob/v0.7.4/docs/agents/language.md#34-successors-and-rebinding) and the [0.7.5 reference](https://github.com/Okkama-lang/okkama/blob/v0.7.5/docs/agents/language.md#34-successors-and-rebinding). Verify idiomatic design by inspecting the source and expectations together. Intentionally incorrect functional designs compile and have explicit observed and domain-expected results; compiler specimens are separate.

## Reproduce

Use the official macOS arm64 archive from [0.7.4](https://github.com/Okkama-lang/okkama/releases/tag/v0.7.4) or [0.7.5](https://github.com/Okkama-lang/okkama/releases/tag/v0.7.5). Set `KIT` to its extracted directory and use the bundled stdlib for that exact release.

- 0.7.4 archive SHA-256: `95fad5cdcf105c56abc21c24b19e2ee6398d95af44690a179bf06b33afa69324`
- 0.7.5 archive SHA-256: `3d1174ed2f3d3c75942ce7cfc441de65d172fa3f64b1609f94dfc2007f5bbc5e`

```sh
python3 tools/check-semantic-state-evolution.py \
  --okkama "$KIT/bin/okkama" --sparrow "$KIT/bin/sparrow" \
  --stdlib "$KIT/lib/okkama/std"
python3 tools/validate.py
python3 -m unittest discover -s validation -v
```

The [manifest](replay.json) records the exact source assemblies, fixed stdout oracles and diagnostic anchors. Use `--case EX-0069` (repeatable) for a focused replay. The runner checks sources and emitted bytecode, compares exact output in both Sparrow modes, fingerprints physically shared sources and checks focused compiler rejections. It does not collect timings.

All eight examples remain proposed candidates. Canonical classification still needs a pinned released 0.8 compiler and stdlib, replay, independent review of the exact revision, and author acceptance. See [verification and independent review](REVIEW.md).
