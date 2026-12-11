# Independent review of the candidate corpus

[Public independent review record: OI-IR-01](https://github.com/Okkama-lang/okkama-idioms/pull/12#issuecomment-7604896519). The reviewer is an independent AI reviewer who implemented none of the examples or the follow-up. The first pass covered [e8a6e51](https://github.com/Okkama-lang/okkama-idioms/commit/e8a6e51f41cff16297a7b5a2cc23f41489040079): all seven pairs, independently derived expectations, and all 14 default-mode runs. The follow-up covers the four EX-0006 files at [c98b2a0](https://github.com/Okkama-lang/okkama-idioms/commit/c98b2a05bdf49602582ccdf4ccadb68f279cb80f). This is a design review, not a human sign-off or additional author approval.

- **EX-0001:** The balances and reachable predecessor snapshots support a single deposit vocabulary; the model does not claim to cover currency exchange.
- **EX-0002:** A parcel and a pallet with the same gross weight can legitimately have different fees under the same quote operation. The oracle now names which two results make that comparison.
- **EX-0003:** Arity overloads are one way to preserve an operation's identity. A default parameter can be the simpler choice for a single default.
- **EX-0004:** The price calculation hides rounding; a promised quote breakdown or rounding schedule may legitimately belong in the contract.
- **EX-0005:** Releasing and dispatching inventory differ even if their parameter and result types are identical. The example applies a dispatch receipt; it does not perform a real shipment. Both alternatives are valid source.
- **EX-0006:** In the revised pair, the gate receives the behavior role and the report receives a cap and an already computed outcome. Both variants match the strengthened six-row oracle. Changing the Team allowance from 20 to 200 flips the final result, which the oracle catches. The role separates policy from the plan representation; with a single concrete dependency that evolves with the gate, using that concrete type may be simpler. This is not evidence of independent provider substitution or proof that the compiler guarantees the quota.
- **EX-0007:** Two concrete collaborators compose a quote. This is not runtime-pluggable pricing and does not show every small tariff warrants wrappers.

The fixture tests measure only the declared cases. Renaming or narrowing a public API can require caller changes even when observed results are unchanged. A future language-level rejection specimen should be a separately classified case, not a broken `before.ok`.

Questions for the author: Which quote details must remain observable when they appear on an invoice or an external contract? Should a next role example include independent providers, or should the corpus first establish when no role is warranted? No answer is assumed here.
