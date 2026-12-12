# OI-029: Semantic Absence, candidate examples

[OI-029](../../../idioms/OI-029.md) asks what an absent value actually means, who owns its interpretation, and whether the value is optional at all. A known absence is not an unanswered question.

| ID | Scenario | Decision to look for |
| --- | --- | --- |
| EX-0086 | [Absence versus sentinel values](absence-versus-sentinel-values/EX-0086.md) | Keep a confirmed zero price distinct from an unestablished price. |
| EX-0087 | [Presence and partial evolution](presence-and-partial-evolution/EX-0087.md) | Distinguish issuing no instruction, clearing a number, and supplying a number. |
| EX-0088 | [Absence versus acquisition failure](absence-versus-acquisition-failure/EX-0088.md) | Offer registration only after confirmed absence, not after an unavailable lookup. |
| EX-0089 | [Ownership of absence semantics](ownership-of-absence-semantics/EX-0089.md) | Let a subscription interpret an absent expiry and the cutoff for both consumers. |
| EX-0090 | [Meaningful defaults and optionality](meaningful-defaults-and-optionality/EX-0090.md) | Apply an explicit default, require a destination, and keep delivery-date alternatives distinct. |

## How to decide

1. Use `Maybe<T>` when a valid value may be present or absent. Keep legitimate payloads, including zero or an empty string, distinct from absence.
2. Use `Presence<T>` when no instruction, clear, and supply are three different intentions. That input contract need not be the object's state representation.
3. Do not collapse a failed lookup into a successful not-found result. That would let callers make decisions the evidence does not support.
4. Keep business interpretations with the object that owns the relevant state. A legitimate informational cap and a semantic query serve different callers.
5. Apply a default only under an established domain policy. Require indispensable input, and use a domain-specific ADT when different reasons for an unavailable value require different actions.

The tagged language references for [0.7.4](https://github.com/Okkama-lang/okkama/blob/v0.7.4/docs/agents/language.md#4-types) and [0.7.5](https://github.com/Okkama-lang/okkama/blob/v0.7.5/docs/agents/language.md#4-types) list both built-in variants and their cases. Replay verifies the specific interactions illustrated here.

This is about designing absence contracts, not a universal policy for throwing errors or banning external pattern matching. See [OI-002](../../../idioms/OI-002.md), [OI-003](../../../idioms/OI-003.md), [OI-004](../../../idioms/OI-004.md), [OI-009](../../../idioms/OI-009.md), [OI-014](../../../idioms/OI-014.md), [OI-028](../../../idioms/OI-028.md), and [OI-060](../../../idioms/OI-060.md).

## Reproduce

Use an official macOS arm64 archive from [0.7.4](https://github.com/Okkama-lang/okkama/releases/tag/v0.7.4) or [0.7.5](https://github.com/Okkama-lang/okkama/releases/tag/v0.7.5). Set `KIT` to the extracted kit and use its matching bundled stdlib.

- 0.7.4 SHA-256: `95fad5cdcf105c56abc21c24b19e2ee6398d95af44690a179bf06b33afa69324`
- 0.7.5 SHA-256: `3d1174ed2f3d3c75942ce7cfc441de65d172fa3f64b1609f94dfc2007f5bbc5e`

```sh
python3 tools/check-semantic-absence.py \
  --okkama "$KIT/bin/okkama" --sparrow "$KIT/bin/sparrow" \
  --stdlib "$KIT/lib/okkama/std"
python3 tools/validate.py
python3 -m unittest discover -s validation -v
```

The [replay manifest](replay.json) lists the exact source assemblies and their fixed stdout expectations. Use `--case EX-0087` for targeted replay. The runner checks the source and bytecode, compares exact stdout in Sparrow JIT and interpreter, and fingerprints physically shared source files. A before oracle may record deliberately flawed outcomes; it does not prescribe them.

All five examples are proposed candidates. Canonical classification still requires the pinned 0.8 compiler and stdlib gate, replay, independent review, and author approval. See [verification and independent review](REVIEW.md).
