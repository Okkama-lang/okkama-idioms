# Failure Boundaries — candidate examples

[OI-038](../../../idioms/OI-038.md) follows [OI-036](../../../idioms/OI-036.md): throw from the responsible object, allow transparent propagation, and intercept only where the receiving boundary can do something meaningful. No mandatory catch layer is introduced.

| Example | Concern |
| --- | --- |
| [EX-0140](transparent-propagation/EX-0140.md) | Transparent propagation |
| [EX-0141](appropriate-recovery/EX-0141.md) | Recovery at the responsible boundary |
| [EX-0142](semantic-translation/EX-0142.md) | Semantic error translation |
| [EX-0143](redundant-translation/EX-0143.md) | Redundant error translation |
| [EX-0144](selective-handling/EX-0144.md) | Selective handling |
| [EX-0145](cleanup-without-catch/EX-0145.md) | Cleanup without interception |
| [EX-0146](cleanup-failure/EX-0146.md) | Failure during cleanup |
| [EX-0147](justified-retry/EX-0147.md) | Semantically justified retry |
| [EX-0148](meaningful-fallback/EX-0148.md) | Meaningful fallback |
| [EX-0149](compensation-boundary/EX-0149.md) | Compensation within a collaboration |
| [EX-0150](isolation-and-cancellation/EX-0150.md) | Failure isolation and cancellation |
| [EX-0151](terminal-boundaries/EX-0151.md) | Terminal application boundaries |

## Replay

Use the [pinned compiler, Sparrow and matching stdlib](REVIEW.md):

```sh
python3 tools/check-failure-boundaries.py --okkama /path/to/okkama --sparrow /path/to/sparrow --stdlib /path/to/std
python3 tools/validate.py
python3 -m unittest discover -s validation -v
```

Repeat `--case ID` to select scenarios. Each assembly is checked, built, verified and run from source and bytecode in both Sparrow engines. Behavioral counterexamples are checked against a shared independent oracle and the exact predicted deviation. Diagnostic fixtures compare exact status, stdout and entry-specific stderr after normalizing source and stdlib directory prefixes. A deliberate nonzero terminal CLI status is not itself a panic. Every run has a fresh working directory.
