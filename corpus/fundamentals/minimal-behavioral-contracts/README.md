# OI-013: Minimal Behavioral Contracts, candidate examples

[OI-013](../../../idioms/OI-013.md) asks what the consumer needs to do, what behavior should remain unavailable, and whether the type already expresses the right contract. A role can narrow an interface with only one implementation; a concrete type is appropriate if it is already the meaningful contract.

| ID | Scenario | Decision to look for |
| --- | --- | --- |
| EX-0054 | [Meaningful behavioral narrowing](meaningful-behavioral-narrowing/EX-0054.md) | A preview receives only rendering, even with one implementation. |
| EX-0055 | [Unnecessary abstraction](unnecessary-abstraction/EX-0055.md) | Keep the concrete square when there is no independent contract to abstract. |
| EX-0056 | [Multiple behavioral contracts](multiple-behavioral-contracts/EX-0056.md) | Narrow the same starting account differently for different consumers; successors don't update other references. |
| EX-0057 | [Role granularity and reuse](role-granularity-and-reuse/EX-0057.md) | Share one rendering contract; allow legitimate overlap with a cohesive review contract. |
| EX-0058 | [Semantic polymorphism](semantic-polymorphism/EX-0058.md) | Use a role for physical areas in the same units; keep the unrelated pixel-area operation on the concrete image. |
| EX-0059 | [Behavioral independence](behavioral-independence/EX-0059.md) | Let preliminary checks see only eligibility, while booking can reserve seats; keep both contracts when quota storage changes. |
| EX-0060 | [Result contract narrowing](result-contract-narrowing/EX-0060.md) | A one-action source can widen access via its result; return a narrower role when that is enough. |
| EX-0061 | [Successor boundary preservation](successor-boundary-preservation/EX-0061.md) | Inferred successor results preserve the restricted behavioral interface. |
| EX-0062 | [Narrowed object composition](narrowed-object-composition/EX-0062.md) | Evolve a composed collaborator through its narrow role while preserving both objects' policies. |
| EX-0063 | [Intentional behavioral transitions](intentional-behavioral-transitions/EX-0063.md) | Construct a different valid domain object with a deliberately different behavioral contract. |

## How to review a boundary

Start with the consumer's real responsibility. Use a [cap](../../../idioms/OI-009.md) for representation and a role for a meaningful behavioral restriction or abstraction. Reuse a role for the same semantic contract, not just the same signature. Check what action results, stored collaborators, collections, and successors make available after the initial boundary. A deliberate lifecycle transition to a different valid object is not the same as narrowing a reference or producing a successor.

Equal output does not establish that two interfaces expose the same behavior. A focused compiler rejection establishes what is unavailable through the chosen reference, not whether a role is justified, whether implementations share domain semantics, or whether the application enforces authorization, revocation, isolation, or single use.

See the official language reference for [0.7.4](https://github.com/Okkama-lang/okkama/blob/v0.7.4/docs/agents/language.md) and [0.7.5](https://github.com/Okkama-lang/okkama/blob/v0.7.5/docs/agents/language.md), particularly the sections on roles, objects, successors and caps. Consult the individual scenario for assumptions and limits. In both replayed releases, a cap selector on a concrete owner worked, while the same selector through a role-typed reference produced `Cap selection requires a full object reference`. This preparation probe is not an extra corpus scenario.

## Reproduce

Use the official macOS arm64 archive from [0.7.4](https://github.com/Okkama-lang/okkama/releases/tag/v0.7.4) or [0.7.5](https://github.com/Okkama-lang/okkama/releases/tag/v0.7.5). Set `KIT` to its extracted directory and use the bundled stdlib for that exact release.

- 0.7.4 SHA-256: `95fad5cdcf105c56abc21c24b19e2ee6398d95af44690a179bf06b33afa69324`
- 0.7.5 SHA-256: `3d1174ed2f3d3c75942ce7cfc441de65d172fa3f64b1609f94dfc2007f5bbc5e`

```sh
python3 tools/check-minimal-behavior.py \
  --okkama "$KIT/bin/okkama" --sparrow "$KIT/bin/sparrow" \
  --stdlib "$KIT/lib/okkama/std"
python3 tools/validate.py
python3 -m unittest discover -s validation -v
```

The [manifest](replay.json) pairs each exact source set with a fixed stdout oracle. Use `--case EX-0059` (repeatable) for a focused replay. The runner checks sources, builds and verifies bytecode, runs both Sparrow modes, reports shared-source hashes, and verifies each isolated rejection's diagnostic. No timings are collected.

All ten examples remain proposed candidates. Canonical classification still needs a pinned released 0.8 toolchain and stdlib, replay with that toolchain, independent review of the exact revision, and author acceptance. See [verification and independent review](REVIEW.md).
