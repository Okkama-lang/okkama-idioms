# Independent review of the candidate corpus

An independent reviewer, who implemented none of the seven scenarios, inspected both variants, rederived the fixture arithmetic and checked all 14 sources and default-mode outputs on Okkama 0.7.4 on macOS arm64. No blocking findings for candidate publication. The review is a design assessment, not additional author approval or a compiler guarantee.

- **EX-0001:** The balances and reachable predecessor snapshots support a single deposit vocabulary; the model does not claim to cover currency exchange.
- **EX-0002:** A parcel and a pallet with the same gross weight can legitimately have different fees under the same quote operation. The oracle now names which two results make that comparison.
- **EX-0003:** Arity overloads are one way to preserve an operation's identity. A default parameter can be the simpler choice for a single default.
- **EX-0004:** The price calculation hides rounding; a promised quote breakdown or rounding schedule may legitimately belong in the contract.
- **EX-0005:** Releasing and dispatching inventory differ even if their parameter and result types are identical. The example applies a dispatch receipt; it does not perform a real shipment. Both alternatives are valid source.
- **EX-0006:** The gate's role-typed reference has a smaller method surface than the presentation caller's concrete value. Both plan instances share a provider; this is not evidence of independent provider substitution, nor that the compiler proves the business cap.
- **EX-0007:** Two concrete collaborators compose a quote. This is not runtime-pluggable pricing and does not show every small tariff warrants wrappers.

The fixture tests measure only the declared cases. Renaming or narrowing a public API can require caller changes even when observed results are unchanged. A future language-level rejection specimen should be a separately classified case, not a broken `before.ok`.

Questions for the author: Which quote details must remain observable when they appear on an invoice or an external contract? Should a next role example include independent providers, or should the corpus first establish when no role is warranted? No answer is assumed here.
