# Semantic Effect Boundaries — candidate examples

These examples accompany [OI-055](../../../idioms/OI-055.md). An immutable handle may represent changing state without exposing how the resource changes. The cases distinguish successors, effects, observation, snapshots and representation; none promotes a candidate or changes the stable verification gate.

| Example | Concern |
| --- | --- |
| [EX-0116](shared-resource-identity/EX-0116.md) | Immutable objects sharing one resource |
| [EX-0117](successor-versus-effect/EX-0117.md) | Successor versus applying an effect |
| [EX-0118](encapsulated-admission/EX-0118.md) | Encapsulated admission state |
| [EX-0119](atomic-composition/EX-0119.md) | Atomic composition and lost updates |
| [EX-0120](live-and-snapshot/EX-0120.md) | Live resource versus immutable snapshot |
| [EX-0121](temporal-effects/EX-0121.md) | Temporal effects and captured instants |
| [EX-0122](transactional-movement/EX-0122.md) | Transactional inventory movement |
| [EX-0123](uncertain-publication/EX-0123.md) | Independent effects and uncertain publication |
| [EX-0124](effect-free-representation/EX-0124.md) | Effect-free text and JSON representation |

## Replay

From the repository root, use the compiler, Sparrow and matching stdlib described in [REVIEW.md](REVIEW.md):

```sh
python3 tools/check-semantic-effect-boundaries.py --okkama /path/to/okkama --sparrow /path/to/sparrow --stdlib /path/to/std
python3 tools/validate.py
python3 -m unittest discover -s validation -v
```

Use repeatable `--case ID` to select cases. Runnable bad alternatives must compile and are checked against the same independent oracle as the corrected design; their distinct bad observation is recorded to ensure divergence is for the intended reason. Compiler-rejection fixtures are checked separately. The runner uses ordinary mode and both Sparrow engines. Guarantees apply only to the operating conditions named by each example.
