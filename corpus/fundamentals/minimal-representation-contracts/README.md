# OI-009: Minimal Representation Contracts, candidate examples

[OI-009](../../../idioms/OI-009.md) starts with a question: does this consumer need information, or does it need the object to do something? A cap exposes information for a specific purpose. It does not give the consumer responsibility for interpreting the object's state.

| ID | Scenario | Decision to look for |
|---|---|---|
| EX-0044 | [Minimal consumer representation](minimal-consumer-representation/EX-0044.md) | Give a consumer the cap type, not an object or a broad view it doesn't need. |
| EX-0045 | [Multiple representations](multiple-representations/EX-0045.md) | Share a cap across consumers with the same needs; allow overlap between distinct contracts. |
| EX-0046 | [Computed representation](computed-representation/EX-0046.md) | Expose the meaningful output, not the internal fields used to produce it. |
| EX-0047 | [Representation independence](representation-independence/EX-0047.md) | Keep the same cap and consumer while changing private storage. |
| EX-0048 | [Representational purity](representational-purity/EX-0048.md) | Acquire changing information through behavior; expose immutable results separately. |
| EX-0049 | [Shared behavior and representation](shared-behavior-and-representation/EX-0049.md) | Delegate one substantial domain calculation instead of copying it into a cap. |
| EX-0050 | [Payment threshold refactoring](payment-threshold-refactoring/EX-0050.md) | Keep the report cap and move payment comparison back to Payment. |
| EX-0051 | [Accessor cap refactoring](accessor-cap-refactoring/EX-0051.md) | Remove a cap with no informational consumer; request the subscription's eligibility answer. |
| EX-0052 | [Representation creep refactoring](representation-creep-refactoring/EX-0052.md) | Keep the stock report contract and remove fields added only for reservation decisions. |
| EX-0053 | [Independent information processing](independent-information-processing/EX-0053.md) | Aggregate representations for a report without recreating any represented object's behavior. |

A compiler check can show that a narrow cap does not expose a particular member, or that a cap body cannot use the owner's `self`. It cannot tell whether every exposed value is necessary, whether a collaborator's action is effect-free, or whether a consumer is implementing the wrong object's rule. Compare the [language reference for 0.7.4](https://github.com/Okkama-lang/okkama/blob/v0.7.4/docs/agents/language.md#313-caps) and [0.7.5](https://github.com/Okkama-lang/okkama/blob/v0.7.5/docs/agents/language.md#313-caps). A cap is a read-only view, not a promise of caching, eager materialization, or authorization.

Use a cap for a renderer, serializer, persistence adapter, or report when it needs an informational contract. Use actions and, where useful, roles when it needs a domain decision or operation. A cap named `State` or arithmetic over cap members isn't automatically wrong; ask who owns the resulting decision. A report can sum amounts from many payments. It should not reconstruct what it means for an individual payment to exceed a threshold. If a cap is growing because behavior is missing, examine the behavior before adding fields. Minimality depends on purpose, not a field count. Persistence and restoration need their own contracts; a report cap need not round-trip the object.

## Reproduce

Use an official macOS arm64 [0.7.4](https://github.com/Okkama-lang/okkama/releases/tag/v0.7.4) or [0.7.5](https://github.com/Okkama-lang/okkama/releases/tag/v0.7.5) archive; set `KIT` to its extracted directory. Archive SHA-256:

- 0.7.4: `95fad5cdcf105c56abc21c24b19e2ee6398d95af44690a179bf06b33afa69324`
- 0.7.5: `3d1174ed2f3d3c75942ce7cfc441de65d172fa3f64b1609f94dfc2007f5bbc5e`

```sh
python3 tools/check-minimal-representation.py \
  --okkama "$KIT/bin/okkama" --sparrow "$KIT/bin/sparrow" \
  --stdlib "$KIT/lib/okkama/std"
python3 tools/validate.py
python3 -m unittest discover -s validation -v
```

The [replay manifest](replay.json) records the source sets, stdout oracles, and separate rejected specimens. Pass `--case EX-0047` (repeatable) to replay selected scenarios; the full run includes the general cap-element rejections. In EX-0047 both alternatives compile against the same physical consumer. The runner reports hashes of shared inputs and checks they remain unchanged. Read the scenario to see whether unchanged results establish compatibility or only preserve the chosen baseline while responsibility moves.

All ten examples remain proposed candidates. Canonical classification requires pinned Okkama 0.8 compiler and stdlib, replay, review of that exact revision, and author acceptance. See [verification and independent review](REVIEW.md).
