# OI-007 candidate verification and review

## Maintainer verification

Official checksum-verified Okkama and Sparrow 0.7.4 and 0.7.5 macOS arm64 release archives, with the matching bundled stdlib in each archive. ICU was not installed or used. For each version: 18 checked source assemblies, 18 successful builds, 18 Sparrow bytecode checks, 36 exact stdout comparisons (18 per engine), and two intended semantic rejections. See the [reproduction instructions](README.md#reproduce).

- EX-0039 negative specimen: action parameter `query` is not a stable permitted input to `once let`.
- EX-0040 negative specimen: `Atomic` is rejected in the memoized expression because it holds changing state. The positive scenario reads the resource outside the memoized expression.
- EX-0042 deliberately differs for empty input: the first version constructs an object before its action fails; the second rejects construction. Equivalent valid cases preserve the same results.
- EX-0043 passes a single physical `consumer.ok` unchanged to all three builds. Its digest is recorded by the replay tool; source compatibility alone does not prove behavior, so all variants must also match the same valid and invalid outcome oracle.

The replay checks public results and failure boundaries. It does not count evaluations, establish cache internals, or measure time, allocation, memory or energy. The language reference, not a double-output test, establishes successful reuse, the retry rule and successor semantics. No Linux or pinned 0.8 verification is claimed.

## Targeted controls

Temporary alternatives were checked outside the committed corpus. The recorded functional controls changed observable behavior, not merely an unobservable execution strategy:

| Example | Incorrect alternative or contract drift | Detection |
|---|---|---|
| EX-0035 | Seed the peak reduction with zero | The all-negative peak is wrong. |
| EX-0036 | Remove the negative-count guard | Invalid input is accepted at construction. |
| EX-0037 | Reverse the distance subtraction | The first mixed-sign label disagrees with the oracle. |
| EX-0038 | Add dimensions instead of multiplying them | The 3-by-4 area disagrees with the oracle. |
| EX-0039 | Use a fixed section instead of the query | Distinct and missing queries no longer have their expected results. |
| EX-0040 | Keep old resource readings in the second acquisition | The later acquisition and new snapshot rows disagree. |
| EX-0041 | Ignore new lot values in the successor | The warmed and cold-predecessor successor rows disagree. |
| EX-0042 | Move the nonempty guard to the query | Construction succeeds and the action rejects, violating the corrected failure phase. |
| EX-0043 | Rename the public constructor's `entries` parameter | The implementation checks alone but the unchanged consumer is rejected. |
| EX-0043 | Change the reported total by one | The valid rows disagree even though the shared consumer still compiles. |

Controls for EX-0035–0037 and EX-0041–0043 were run on 0.7.5; EX-0038–0040 controls were caught by both engines on each version. For both rejection files, changing only `once let` to ordinary `let` allowed source checks, builds and both engines on both versions. The controls are not benchmark results and are not part of the replay inputs.

## Independent architectural review

Reviewer **OI-IR-05** (independent of implementation) inspected all nine candidates and replayed a fresh Git archive of [`40acfc83d8c5dec1545fd986273db4149ea51e96`](https://github.com/Okkama-lang/okkama-idioms/commit/40acfc83d8c5dec1545fd986273db4149ea51e96) with freshly extracted, checksum-verified official 0.7.4 and 0.7.5 kits. The reviewer reproduced 72 exact outputs, four intended rejections across the two releases, and EX-0043's shared consumer SHA-256 `3a5f6f89464d0fb191d26657db76af4224877ca0b814dea944e09bda3946a061`. The reviewer independently checked both ordinary-`let` controls, the documentation links, repository validation (7 templates and 53 records), and 10 validation unit tests. The review did not independently repeat the maintainer's functional mutations.

The reviewer found no blocking issues and recommended distinguishing semantic equivalence from whether eager work pays for itself in EX-0043. This was clarified, and OI-IR-05 reaffirmed [`c9027d070f1f35de6cc250097929d47a3e63d634`](https://github.com/Okkama-lang/okkama-idioms/commit/c9027d070f1f35de6cc250097929d47a3e63d634), verifying that the sole intervening change was that explanatory paragraph. The executable sources, oracles, metadata, manifest and runner are identical; this was a diff review, not a new replay. This evidence does not promote any candidate to canonical.
