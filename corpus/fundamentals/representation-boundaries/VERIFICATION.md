# Verification

Replay target: official **Okkama 0.8.2 / Sparrow 0.8.2** on macOS arm64,
tag commit [2ed8a943fec6f69f8e322c22a869ceabff213bd3](https://github.com/Okkama-lang/okkama/commit/2ed8a943fec6f69f8e322c22a869ceabff213bd3),
tagged `std` tree `0a835637844fe8cbde368c0fd5814a014de19c1c`. The compiler,
runtime and standard library were taken from the same official tar archive;
its checksum matched the published sidecar. `OKKAMA_STDLIB_DIR` was set to
the shipped library for all routes.

| Input | SHA-256 |
| --- | --- |
| Release archive (macOS arm64) | `3ba1be4f1bca578e4089d2063dd2e2842cc47548c47ffc893b20e333118361ad` |
| Compiler binary | `d3bed13882204a2430fd27049e39a54e62d435a47d1b5164b72b71ed2483aa4f` |
| Sparrow binary | `143049933ac8a520e47bab75779333876ad87331955571f0ffc5d4e8047909b6` |
| EX-0179 shared consumer | `45a8cc00d9c18a8b3d254408ae4d596211a070137611ad1e17aef1a25fa523ff` |

| Example | Checked, built, bytecode verified | Exact-output runs (source/bytecode × JIT/interpreter) |
| --- | ---: | ---: |
| EX-0176 | 2 | 8 |
| EX-0177 | 2 | 8 |
| EX-0178 | 1 | 4 |
| EX-0179 | 2 | 8 |
| EX-0180 | 1 | 4 |
| EX-0181 | 1 | 4 |
| EX-0182 | 1 | 4 |
| EX-0183 | 1 | 4 |
| **Total** | **11** | **44** |

EX-0183's separate check passed its legal counterpart and rejected the
negative specimen at the intended semantic check: `self is not available
inside a cap field`. This demonstrates the language restriction on `self`,
not a general compiler guarantee that any permitted representation is effect-free.
The empty-table observations and source review support the example's purity claim.

Catalogue validator: seven templates and 220 records; ten validation tests
passed. No other releases, Linux, concurrency, production migration, or
canonical gate were tested. This is not a replay of Renewal itself.

## Independent review: EO-004-IR-01

Reviewer: independent automated architecture reviewer EO-004-IR-01, not
involved in drafting the proposal or implementing the examples. Reviewed
proposal `c6f3152a591c6a56531383405208659b45c6973b` ([PR #50](https://github.com/Okkama-lang/okkama-idioms/pull/50))
and candidate source `8783c9b7add7b5c10044dd1b389bcb9723b77d04`
([PR #51](https://github.com/Okkama-lang/okkama-idioms/pull/51)). The following
record summarizes its independent report. No blocking findings; this is
not author acceptance.

- EX-0176 and EX-0177: five typed values and unchanged INSERT semantics,
  apostrophe round trip, two independently observed writes, one shared binding
  contract. Moving five wrappers in a single write does not remove them.
- EX-0178 and EX-0179: narrow distinct report and persistence views; one physical
  consumer and unchanged SQLite values across different private layouts.
- EX-0180 and EX-0181: register-specific SQLite bounds, NULL and empty kept
  distinct; strict row decoding preserves typed failure rather than returning absence.
- EX-0182 and EX-0183: dialect selection remains with the exporter; database
  mutation follows the explicit recording operation, not cap acquisition.
  The isolated rejection is not a test of general purity.

The reviewer independently reproduced the full matrix above and validation
(7 templates, 220 records, 10 unit tests). Four temporary changes, none committed,
passed the compiler but disagreed with the source/JIT oracle: swap the code/name
bindings only in the quote write, collapse a NULL note to empty, force a comma
in the exporter, and write before the read-only observation.

Implementer-side source checks also caught a wrong interval binding, swapped
quote price/count, and decoding every row as absent. A compiling duplicate
recording operation was rejected by the oracle's single-row read
(`TooManyRows.exceeded`). These are focused controls, not a mutation suite
or additional platform coverage.

## Review corrections: EO-004-IR-02

The source and oracle revision is
`05c4c6abe62d956cb6e96109e1b4bb17cf08c954`. The table above was reproduced in
full on this revision using the same official 0.8.2 macOS arm64 kit and bundled
stdlib: 11 source checks, 11 builds, 11 bytecode verifications, and 44 exact
outputs across source/bytecode × JIT/interpreter. The EX-0183 legal control and
exact `self` diagnostic passed; catalogue validation (7 templates, 220 records)
and all 10 validation tests passed. No other toolchain or platform was tested.

- EX-0176 and EX-0177: `Ledger` consumes `Plan::Stored` before and
  `Plan::SqlPlan` after; callers select the cap in both variants. SQL,
  ordering and written rows are unchanged. Six temporary substitutions
  (passing the full `Plan` at each call site) were rejected as having no action
  accepting `Plan`; the compiler reported the expected cap parameter.
- EX-0180: the independent SQLite read distinguishes NULL, empty text and
  literal `"<NULL>"`. The range checks and zero remain. Binding either
  literal `"<NULL>"` or empty text instead of actual NULL failed the oracle
  in all four routes.
- EX-0181: the oracle checks column `seats`, expected type `int`,
  `DbValueKind.text` and the exact nonempty rendered
  `WrongDbValue.detailed(DbValueKind.integer, DbValueKind.text)` cause in
  the pinned library. Dropping the cause or treating the decode error as
  absence failed in all four routes.
- EX-0183: the cap is now `StockArrival::ArrivalRow` in the runnable
  and compiler-control fixtures. Early or duplicate recording still fails
  in all four routes. Incorrect interval/quote bindings and a fixed export
  delimiter also failed in all four routes. No temporary mutant was committed.

EO-004-IR-02, an independent automated reviewer not involved in the
correction, inspected the exact source commit above, confirmed EX-0178,
EX-0179, EX-0182 and the proposal were unchanged, and independently
reproduced the matrix, diagnostic control and catalogue tests. No blocking
findings. EO-004-IR-01 remains tied to the earlier revision; neither review
constitutes author acceptance or canonical classification.
