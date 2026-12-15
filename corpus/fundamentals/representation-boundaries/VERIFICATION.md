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
