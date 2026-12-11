# OI-003: Valid by Construction, candidate examples

These alternatives illustrate accepted [OI-003 — Valid by Construction](../../../idioms/OI-003.md). A constructor establishes what must be true for the object to exist. It need not establish that a later action will be allowed or succeed. Judge computation, normalization and delegation by the invariant they serve, not by how many lines they take.

| ID | Scenario | What to look for |
|---|---|---|
| EX-0016 | [Construction invariants](construction-invariants/EX-0016.md) | A second consumer can bypass an external check, but not an invariant owned by the rectangle. |
| EX-0017 | [Delayed validation](delayed-validation/EX-0017.md) | An empty sequence changes from a later failure to a construction failure. |
| EX-0018 | [Unnecessary validation objects](unnecessary-validation-objects/EX-0018.md) | Compare a validation-only wrapper, primitive arguments, and a domain object with its own behavior. |
| EX-0019 | [Constructor overloading](constructor-overloading/EX-0019.md) | Alternative signatures must not make a weaker contract available. |
| EX-0020 | [Construction as behavior](construction-as-behavior/EX-0020.md) | Subscription construction is not an email-policy query. |
| EX-0021 | [Constructor as business process](constructor-as-business-process/EX-0021.md) | Explicit enrollment, not construction or private constructor delegation, owns workflow effects. |
| EX-0022 | [Complex invariant validation](complex-invariant-validation/EX-0022.md) | A complete graph traversal can belong to construction; a cycle in any component matters. |
| EX-0023 | [Validity vs operational eligibility](validity-vs-operational-eligibility/EX-0023.md) | An account with no funds is valid even if a new withdrawal would fail. |
| EX-0024 | [External failure](external-failure/EX-0024.md) | Configuration validity and a request's outcome are distinct; the client need not probe at construction. |
| EX-0025 | [Successor invariants](successor-invariants/EX-0025.md) | Every resulting stock state needs to be valid; even a successful successor leaves the original untouched. |

Each case specifies its oracle independently of the programs. Read its contract before reading the expected output. Some alternatives intentionally differ on failure timing, state validity or the placement of effects; matching output on the valid path does not imply complete behavioral equivalence. Separation of these cases is part of the lesson, not an inconsistency to hide. No sample makes a real payment, uses a server, or changes a database.

The [v0.7.4 language reference](https://github.com/Okkama-lang/okkama/blob/v0.7.4/docs/agents/language.md#32-constructors) permits full constructors to express an expected failure with `confirm … else throw …`; a bare failing `confirm` is not a catchable domain failure. The compiler does not decide which application responsibility belongs in construction. The same distinction applies to overloaded constructors and successors.

## Reproduce

Use the [published Okkama 0.7.4 macOS arm64 release](https://github.com/Okkama-lang/okkama/releases/tag/v0.7.4). Extract `okkama-0.7.4-macos-aarch64.tar.gz` without installing and set `KIT` to the extracted folder. Archive SHA-256: `95fad5cdcf105c56abc21c24b19e2ee6398d95af44690a179bf06b33afa69324`. Compiler, Sparrow and bundled stdlib VERSION are 0.7.4; the bundled stdlib is selected explicitly. The same replay was also checked against the [0.7.5 macOS arm64 release](https://github.com/Okkama-lang/okkama/releases/tag/v0.7.5), with its matching stdlib (archive SHA-256 `3d1174ed2f3d3c75942ce7cfc441de65d172fa3f64b1609f94dfc2007f5bbc5e`).

```sh
python3 tools/check-valid-by-construction.py \
  --okkama "$KIT/bin/okkama" --sparrow "$KIT/bin/sparrow" \
  --stdlib "$KIT/lib/okkama/std"
python3 tools/validate.py
python3 -m unittest discover -s validation -v
```

Pass `--case EX-0022` to replay one case. The replay checks source, builds and verifies bytecode, then compares stdout byte for byte in both JIT and interpreter. When alternatives intentionally differ, each has its own expected file. This is a manual replay on a pinned 0.7.x release, separate from the hosted metadata check.

These examples remain proposed candidates. Canonical status requires the pinned 0.8 replay, independent review under that release, and author acceptance. See the [review record](REVIEW.md) for revision-specific evidence.
