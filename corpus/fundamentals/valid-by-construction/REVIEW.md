# Independent idiomatic review: OI-003

- Reviewer: **OI-IR-02**, a separate AI reviewer that did not implement or edit the examples.
- Scope: candidate sources, scenario contracts, metadata, and fixed stdout oracles at [`40690932fc8d14444f5c4aca0ee35377bd7c2c20`](https://github.com/Okkama-lang/okkama-idioms/commit/40690932fc8d14444f5c4aca0ee35377bd7c2c20). This later record does not extend that review to a different source revision.
- Verdict: no blocking findings for opening the candidate PR. This is not author approval or canonical status.

## Findings and resolutions

- **Failure phase was not always observable.** Early versions of EX-0016 and EX-0019 could label an error from `area()` as construction failure. Their action catches now produce a distinct result. EX-0020, EX-0022, EX-0023 and EX-0025 now scope the relevant catches to the constructor and query only after successful construction. EX-0017 already distinguished both boundaries. The distinction matters even when both alternatives throw the same typed error.
- **External-failure matrix needed the down/invalid case.** EX-0024 now includes invalid configuration with the transport both up and down. Neither invalid case produces transport effects. Its revised constructor does not probe; the same collaborator can become unavailable after construction.
- **The difficult algorithm remains legitimate.** EX-0022 validates endpoints first and traverses all components to establish acyclicity; the oracle checks a diamond, repeated arcs and a cycle in a disconnected component. EX-0018's `Length` adds independently exercised scaling and typed area calculation, rather than hiding a getter under a behavioral name.
- **Operation outcomes are not inherent validity.** The enrollment traces in EX-0021 make the constructor/workflow boundary observable. EX-0023 and EX-0025 keep legitimate zero states and check that successful and unsuccessful successor operations do not change the original.

## Verification

The reviewer replayed an archive of the exact source revision on official macOS arm64 Okkama 0.7.4 and 0.7.5, each with its bundled Sparrow and stdlib, without ICU. Each release completed 21 source checks, 21 builds, 21 bytecode verifications, and 42 exact stdout comparisons (21 variants in JIT and interpreter). Repository validation covered 7 templates and 31 records; all 10 validation unit tests passed. The implementers separately checked formatting and replayed the suite.

The implementers challenged the fixed oracles with 11 runnable domain mutations in temporary copies. Both engines detected each change. The reviewer did not independently rerun the mutation probes.

| ID | Incorrect alternatives detected |
|---|---|
| EX-0016 | Remove rectangle validation; move the guard to `area()` so the failure occurs too late. |
| EX-0017 | Move the nonempty check to the queries. |
| EX-0018 | Ignore the scale factor. |
| EX-0019 | Remove the single-side overload's guard. |
| EX-0020 | Omit the revised subscription constructor's email invariant. |
| EX-0021 | Notify before attempting payment. |
| EX-0022 | Check only the component reached from vertex 0; move the cycle check into `arc_count()`. |
| EX-0024 | Contact the transport from construction and swallow the expected availability error. |
| EX-0025 | Allow removal to produce negative stock. |

No mutation sources are in the corpus. The fixtures are not a formal proof, Linux or production-network verification, or a substitute for the pinned 0.8 replay and subsequent review and owner acceptance.

## Focused follow-up: EX-0023 and EX-0025

- Reviewer: **OI-IR-03**, a separate AI reviewer that did not implement or edit the corrections.
- Scope: the four changed Okkama sources and two explanations at [`47cf118fae3256d2d21f5a91f4ca85e7f75e546d`](https://github.com/Okkama-lang/okkama-idioms/commit/47cf118fae3256d2d21f5a91f4ca85e7f75e546d), compared with [`d7c7e47cbf11b3cb1a57f714977d9d95a45e5dde`](https://github.com/Okkama-lang/okkama-idioms/commit/d7c7e47cbf11b3cb1a57f714977d9d95a45e5dde). OI-IR-02 remains scoped to its earlier revision.
- Verdict: no blockers in the two corrected candidates. The read-only `Account::Balance` and `Stock::StockLevel` caps report snapshot state without moving withdrawal eligibility or removal rules into consumers. The constructors and successor actions are unchanged. The before variant still rejects opening an account at zero and still exposes negative stock after an excessive removal in its separate stock example. The four fixed oracles, the other eight examples and candidate metadata did not change.
- Independent replay: from an archive of the reviewed revision, official macOS arm64 Okkama and Sparrow 0.7.4 and 0.7.5, each with its bundled stdlib, without ICU. Per release: four source checks, four builds, four bytecode verifications and eight exact stdout comparisons across JIT and interpreter. The reviewer did not replay the other eight examples or run mutation probes.
- Implementer replay: from an archive of the same revision, all 21 variants on each of those releases passed source checks, builds and bytecode checks, with 42 exact stdout runs per release. Repository validation covered seven templates and 31 records; ten validation unit tests passed. No Linux or pinned 0.8 replay was performed. This record does not promote candidates or replace final author review.
