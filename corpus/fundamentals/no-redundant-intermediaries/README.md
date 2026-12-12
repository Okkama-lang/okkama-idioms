# OI-060: No Redundant Intermediaries, candidate examples

[OI-060](../../../idioms/OI-060.md) asks what meaningful responsibility would disappear if a caller worked directly with the collaborator. A functionally correct forwarding layer can fail that test. A small object can pass it even if it makes only one delegated call.

| ID | Scenario | Decision to look for |
| --- | --- | --- |
| EX-0080 | [Forwarding services](forwarding-services/EX-0080.md) | Remove a chain that only forwards product lookup. Preserve its justified search contract. |
| EX-0081 | [Artificial facades](artificial-facades/EX-0081.md) | Keep catalogue and inventory responsibilities separate instead of collecting them behind a pass-through facade. |
| EX-0082 | [Speculative factories](speculative-factories/EX-0082.md) | Call the constructor directly when there is no construction policy; keep composition that interprets real configuration. |
| EX-0083 | [Semantic adaptation](semantic-adaptation/EX-0083.md) | Keep the adapter that translates the application interaction into the external protocol. Its size is irrelevant. |
| EX-0084 | [Meaningful decoration](meaningful-decoration/EX-0084.md) | Remove identity forwarding; retain delivery auditing only where it is independently required. |
| EX-0085 | [Meaningful orchestration](meaningful-orchestration/EX-0085.md) | Keep preparation and delivery sequencing as a real application operation, including the preparation failure path. |

## How to review an intermediary

1. Name the consumer's operation and the responsibility of each collaborator.
2. Compare direct collaboration with the intermediary. If only the route or method name changes, preserve the existing contract and remove the duplicate layer.
3. If removing it also removes a required translation, construction choice, audit effect, or workflow rule, preserve that responsibility at its proper boundary. Do not use call count, class names, or unchanged ordinary output as the criterion.
4. Verify equivalent behavior where layers disappear and the intentional differences where the retained object contributes something. Functional replay checks the behavior, not the architecture.

[OI-028 EX-0078](../semantic-alternatives/alternatives-versus-polymorphism/EX-0078.md) already shows how a forwarding-only service was removed while keeping a delivery role and interpreting channel preference at composition. This corpus does not change that example or establish a prohibition on services, facades, factories, adapters, or decorators.

## Reproduce

Use the official macOS arm64 archive from [0.7.4](https://github.com/Okkama-lang/okkama/releases/tag/v0.7.4) or [0.7.5](https://github.com/Okkama-lang/okkama/releases/tag/v0.7.5). Set `KIT` to its extracted directory and use the bundled stdlib for that exact release.

- 0.7.4 archive SHA-256: `95fad5cdcf105c56abc21c24b19e2ee6398d95af44690a179bf06b33afa69324`
- 0.7.5 archive SHA-256: `3d1174ed2f3d3c75942ce7cfc441de65d172fa3f64b1609f94dfc2007f5bbc5e`

```sh
python3 tools/check-no-redundant-intermediaries.py \
  --okkama "$KIT/bin/okkama" --sparrow "$KIT/bin/sparrow" \
  --stdlib "$KIT/lib/okkama/std"
python3 tools/validate.py
python3 -m unittest discover -s validation -v
```

The [manifest](replay.json) records the exact source assemblies and fixed stdout oracles. Use `--case EX-0084` (repeatable) for a focused replay. The runner checks sources and emitted bytecode, compares exact output in both Sparrow modes, and fingerprints physically shared sources. It does not collect timings.

All six examples remain proposed candidates. Canonical classification still needs a pinned released 0.8 compiler and stdlib, replay, independent review of the exact revision, and author acceptance. See [verification and independent review](REVIEW.md).
