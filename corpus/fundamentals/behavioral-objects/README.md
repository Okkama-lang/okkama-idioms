# OI-001: Behavioral Objects, candidate examples

Paired demonstrations of [OI-001 — Behavioral Objects](../../../idioms/OI-001.md). Each scenario has an independent, fixed oracle in `expected.txt`. Both variants are valid Okkama, and both must meet the same domain expectations. Callers in the two fixtures can use different APIs: this tests observable domain behaviour within the scenarios, not source compatibility.

| ID | Scenario | Observable question |
|---|---|---|
| EX-0001 | [Semantic Naming](semantic-naming/EX-0001.md) | Do deposits affect only the currency compartment they target? |
| EX-0002 | [Type Overloading](type-overloading/EX-0002.md) | Can one quoting action handle meaningful parcel and pallet types? |
| EX-0003 | [Arity Overloading](arity-overloading/EX-0003.md) | Do implicit and explicit quantities quote the same service? |
| EX-0004 | [Implementation Encapsulation](implementation-encapsulation/EX-0004.md) | Does the parcel price stay correct at rounding boundaries when the strategy is private? |
| EX-0005 | [Distinct Behaviors](distinct-behaviors/EX-0005.md) | Do releases and dispatch receipts produce different inventory effects? |
| EX-0006 | [Role Contracts](role-contracts/EX-0006.md) | Can the upload gate use the same policy through a narrower contract? |
| EX-0007 | [Behavioral Composition](behavioral-composition/EX-0007.md) | Can freight and packing change independently without changing the public quote? |

## Reproduce

Use the [published Okkama 0.7.4 macOS arm64 archive](https://github.com/Okkama-lang/okkama/releases/tag/v0.7.4). The tested archive, `okkama-0.7.4-macos-aarch64.tar.gz`, has SHA-256 `95fad5cdcf105c56abc21c24b19e2ee6398d95af44690a179bf06b33afa69324`. Extract without installing and set `KIT` to the extracted folder. The same standard-library snapshot ships in the archive; its VERSION file reads `0.7.4`. No ICU or third-party packages are needed for these cases.

```sh
python3 tools/check-behavioral-objects.py \
  --okkama "$KIT/bin/okkama" --sparrow "$KIT/bin/sparrow" \
  --stdlib "$KIT/lib/okkama/std"
python3 tools/validate.py
python3 -m unittest discover -s validation -v
```

The runner checks and builds each variant in isolation, verifies the bytecode, and compares stdout to the oracle in Sparrow JIT and interpreter modes. Do not compile the two variants in a directory as one program.

## Evidence and next steps

On the checksum-verified archive: **14 source checks, 14 builds, 14 bytecode checks, 28 exact-output executions**. All passed; the metadata validator and its 10 tests also passed. The repository-wide CI validates metadata only; this replay is separate and opt-in.

[Independent review and limitations](REVIEW.md). These entries remain **proposed candidates**. Canonical classification still requires the pinned 0.8 replay gate, the project's review and approval process, and any refinements the author requests.
