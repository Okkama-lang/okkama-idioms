# OI-007 candidate verification and review

## Maintainer verification

Official checksum-verified Okkama and Sparrow 0.7.4 and 0.7.5 macOS arm64 release archives, with the matching bundled stdlib in each archive. ICU was not installed or used. For each version: 18 checked source assemblies, 18 successful builds, 18 Sparrow bytecode checks, 36 exact stdout comparisons (18 per engine), and two intended semantic rejections. See the [reproduction instructions](README.md#reproduce).

- EX-0039 negative specimen: action parameter `query` is not a stable permitted input to `once let`.
- EX-0040 negative specimen: `Atomic` is rejected in the memoized expression because it holds changing state. The positive scenario reads the resource outside the memoized expression.
- EX-0042 deliberately differs for empty input: the first version constructs an object before its action fails; the second rejects construction. Equivalent valid cases preserve the same results.
- EX-0043 passes a single physical `consumer.ok` unchanged to all three builds. Its digest is recorded by the replay tool; source compatibility alone does not prove behavior, so all variants must also match the same valid and invalid outcome oracle.

The replay checks public results and failure boundaries. It does not count evaluations, establish cache internals, or measure time, allocation, memory or energy. The language reference, not a double-output test, establishes successful reuse, the retry rule and successor semantics. No Linux or pinned 0.8 verification is claimed.
