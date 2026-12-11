# OI-004: Semantic Constructors, candidate examples

These nine examples illustrate [OI-004 — Semantic Constructors](../../../idioms/OI-004.md). They distinguish the facts needed to create an object from the details needed to initialize its current storage. The same distinction applies to behavior and representation: the consumer's needs, not the field layout, determine each public contract.

| ID | Scenario | Alternatives and focus |
|---|---|---|
| EX-0026 | [Construction contract independence](construction-contract-independence/EX-0026.md) | Origin and dimensions versus opposite corners; one shared client, same named interface and geometry. |
| EX-0027 | [Semantic inputs](semantic-inputs/EX-0027.md) | Caller-supplied redundant offset versus a window derived from independent inputs. |
| EX-0028 | [Intentional shorthand](intentional-shorthand/EX-0028.md) | Intentional shorthand, exposure of a technical bound, and a full constructor preserving the intentional public name. |
| EX-0029 | [Named arguments](named-arguments/EX-0029.md) | Equivalent call sites, obvious and ambiguous short calls, and the actual named-only shorthand rule. |
| EX-0030 | [Meaningful defaults](meaningful-defaults/EX-0030.md) | Duplicated overloads, a meaningful default, a sentinel, and a revised default with an unchanged consumer. |
| EX-0031 | [Semantic constructor overloading](semantic-constructor-overloading/EX-0031.md) | Meaningfully different input forms for the same interval, subject to the same invariant. |
| EX-0032 | [Large construction contracts](large-construction-contracts/EX-0032.md) | A cohesive 15-input request contract versus the same request coupled to unrelated invoice routing. |
| EX-0033 | [Composition over constructor explosion](composition-over-constructor-explosion/EX-0033.md) | Legal overloads, named defaults, and transport/policy composition with an unchanged client implementation when extended. |
| EX-0034 | [Independent public contracts](independent-public-contracts/EX-0034.md) | Two subscription representations, one unchanged consumer, semantic behavior and two distinct public caps. |

## What the alternatives establish

- **Names:** Named calls make the contract visible; positional calls still depend on order, types, arity and meaning. The three-argument guideline is not a compiler rule. Shorthand is named-only and can be intentional; a full constructor can preserve the public name while changing storage.
- **Inputs:** Default values are part of the public contract. Neither defaults nor new types exist just to eliminate other signatures. Semantic alternatives may warrant overloads. A many-argument call is not inherently a bad contract, and a builder does not fix mixed responsibilities.
- **Boundaries:** Composition addresses independent behavior, not an arbitrary arity target. Caps can be selective and need not be reconstruction schemas. Restoration, if required, is a separate contract. Passing an example on a transitional compiler does not certify a design or change the language specification.

## Reproduce

The [0.7.4](https://github.com/Okkama-lang/okkama/releases/tag/v0.7.4) and [0.7.5](https://github.com/Okkama-lang/okkama/releases/tag/v0.7.5) macOS arm64 release archives supply the corresponding compiler, Sparrow and stdlib. Extract without installing; set `KIT` to one extracted directory. Archive SHA-256: 0.7.4 `95fad5cdcf105c56abc21c24b19e2ee6398d95af44690a179bf06b33afa69324`, 0.7.5 `3d1174ed2f3d3c75942ce7cfc441de65d172fa3f64b1609f94dfc2007f5bbc5e`. See the language reference for [constructors](https://github.com/Okkama-lang/okkama/blob/v0.7.5/docs/agents/language.md#32-constructors) and [caps](https://github.com/Okkama-lang/okkama/blob/v0.7.5/docs/agents/language.md#313-caps).

```sh
python3 tools/check-semantic-constructors.py \
  --okkama "$KIT/bin/okkama" --sparrow "$KIT/bin/sparrow" \
  --stdlib "$KIT/lib/okkama/std"
python3 tools/validate.py
python3 -m unittest discover -s validation -v
```

Use `--case EX-0026` (repeatable) to select scenarios. For EX-0026 and EX-0034 the checker passes the same physical `consumer.ok` directly to each compile and switches only the implementation source. It verifies and prints the shared source digest. It checks sources, builds and verifies the bytecode, then checks each engine's stdout against the prewritten oracle. Equivalent variants share expectations; intentionally different contracts use the documented rows of variant-specific oracles. GitHub's repository validation is separate from this local compiler replay.

These remain proposed candidates. The pinned 0.8 replay, review on that revision and author acceptance are still required for canonical classification. See [review and verification](REVIEW.md).
