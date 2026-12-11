# OI-002: Behavioral Autonomy, candidate examples

These scenarios illustrate accepted [OI-002 — Behavioral Autonomy](../../../idioms/OI-002.md). A semantic query can return a value, even a stored value. The distinction is whether the response expresses the object's responsibility, or lends out representation so the caller can reconstruct that responsibility. This does not make all requests for information bad, and it does not require putting the collaborators' decisions into one object.

| ID | Scenario | What changes |
|---|---|---|
| EX-0008 | [State interpretation](state-interpretation/EX-0008.md) | A workshop asks for area; the rectangle interprets dimensions or coordinates. |
| EX-0009 | [Behavioral invariants](behavioral-invariants/EX-0009.md) | The account owns the withdrawal checks and returns a successor only on success. |
| EX-0010 | [Semantic queries](semantic-queries/EX-0010.md) | The coordinator uses the customer’s permission to route an expired subscription; the revised subscription answers expiry itself. |
| EX-0011 | [Representation through caps](representation-through-caps/EX-0011.md) | A directory exporter uses a deliberate projection while contact permission remains behavior. |
| EX-0012 | [Representation independence](representation-independence/EX-0012.md) | Private naming becomes a composed object, with the same typed cap, role and literal consumer file. |
| EX-0013 | [Representation misuse](representation-misuse/EX-0013.md) | Both render an invoice using the same cap; only the better collection path asks the invoice for the amount due. |
| EX-0014 | [Autonomous delegation](autonomous-delegation/EX-0014.md) | An insurance policy can delegate internal pricing while preserving the premium contract and literal consumer. |
| EX-0015 | [Responsibility boundaries](responsibility-boundaries/EX-0015.md) | Compare external state interpretation, absorbing alert policy into a payment, and collaboration that avoids both. |

The samples are functionally equivalent for the independently specified use cases, not necessarily source-compatible API replacements. A cap is a contract to which clients can intentionally couple; its existence does not justify recomputing domain behavior from it. The compiler checks language and types, not whether a policy was assigned to its appropriate owner.

## Reproduce

Use the [published Okkama 0.7.4 macOS arm64 archive](https://github.com/Okkama-lang/okkama/releases/tag/v0.7.4). Its filename is `okkama-0.7.4-macos-aarch64.tar.gz`, SHA-256 `95fad5cdcf105c56abc21c24b19e2ee6398d95af44690a179bf06b33afa69324`. Extract without installing and set `KIT` to the extracted folder. The bundle's stdlib VERSION is `0.7.4`; no external package or ICU was used.

```sh
python3 tools/check-behavioral-autonomy.py \
  --okkama "$KIT/bin/okkama" --sparrow "$KIT/bin/sparrow" \
  --stdlib "$KIT/lib/okkama/std"
python3 tools/validate.py
python3 -m unittest discover -s validation -v
```

The runner uses one copy of the same `consumer.ok` for both builds in EX-0012 and EX-0014. In EX-0015 it builds and runs A (`before.ok`), B (`absorbed.ok`) and C (`after.ok`) separately. Each result is compared to its explicit `expected.txt`, not to the other program. The initial reviewed revision completed 17 checks and builds, 17 bytecode verifications, and 34 exact-output JIT/interpreter comparisons. The current EX-0010 permission-and-routing pair was separately replayed (two source checks, two builds, two bytecode checks, and four exact-output comparisons); this follow-up did not replay the other scenarios. Repository metadata and its 10 tests passed separately. The hosted repository check does not substitute for the manual pinned replay.

## Oracle challenges

The implementers challenged each oracle in a temporary copy: eight deliberately wrong but runnable variants were detected; none is committed.

| ID | Changed behavior that the oracle detected |
|---|---|
| EX-0008 | Sum side lengths instead of multiplying them. |
| EX-0009 | Allow a zero withdrawal. |
| EX-0010 | Delay expiry by treating equality with the cutoff as unexpired (also detected in the revised permission-and-routing pair). |
| EX-0011 | Export the wrong account number. |
| EX-0012 | Invert the composed name's family-name match. |
| EX-0013 | Subtract instead of adding the assessed invoice tax. |
| EX-0014 | Drop the bundle credit. |
| EX-0015 | Treat the exact notification threshold as alert-worthy. |

See [independent review](REVIEW.md) for the exact reviewed revision, review scope, and limits. These are proposed candidates. Canonical status still requires the pinned 0.8 gate, independent review under that release and author acceptance.
