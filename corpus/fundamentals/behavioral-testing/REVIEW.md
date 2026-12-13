# Verification and architectural review

OI-061 is proposed for author review. The ten examples are candidates.
No compiler, stable-release, canonical, or enforcement gate is changed.

## Pinned environment

- Okkama and Sparrow 0.9.0-dev, [core commit `4d7d3201188505ccb114b58855b3ba0c000720f9`](https://github.com/Okkama-lang/okkama/commit/4d7d3201188505ccb114b58855b3ba0c000720f9), matching stdlib tree `c13fa7caaf18d862759b1a5b5f8ed8b664d03540`.
- macOS arm64, rustc 1.97.1 (8bab26f4f 2026-07-14), locked build:
  `RUSTFLAGS='--cfg okkama_release -C force-frame-pointers=yes' cargo build --release --locked -p okkama-cli -p sparrow-cli`.
- Binary SHA-256: Okkama `33838890085147b59fb2eae294829cee1852f29eda544523c2fc79c2d3a24799`; Sparrow `190483262a475f3aed62e17f9b91c8c12290e1d40b818ee1d1d2bedcf2ef102b`.
- [Pinned language reference](https://github.com/Okkama-lang/okkama/blob/4d7d3201188505ccb114b58855b3ba0c000720f9/docs/agents/language.md#312-tests-and-fakes), section 3.12: native discovery and assertions, typed `test.throws`, visibility, and native role fakes. Consulted the two pinned CLIs for test-mode switches and verified their actual behavior.

## Implementation replay

- 16 passing implementation variants across ten examples; each passed
  `check -t`, `build -t` and `sparrow check`, and all native tests in four
  routes: `okkama run -t --report json` and `sparrow test`, each with JIT and
  interpreter. This yields 64 successful suite executions.
- 12 disposable compiling controls also passed source checks, compilation
  and bytecode verification. All 48 native negative runs failed with exit 1,
  the expected named test failures and exact assertion details in the
  [manifest](replay.json); other tests in each suite still passed. A missing
  typed failure is reported by the native `test.throws` assertion as a test
  panic, not as a catchable domain failure or an application panic test.
- In all, 28 test artifact builds, 112 suite executions and 348 named native
  test outcomes; the separate entry-point probe also verified ordinary
  `main` versus test discovery for source and bytecode in both engines.
  The source runner produced native JSON; the pinned bytecode runner
  produced human-readable named reports. No bytecode JSON route was used.
- Six pairs used physically shared, unchanged test files:

| Case | Shared `tests.ok` SHA-256 |
| --- | --- |
| EX-0167 | `0b7ae4135c97d8750fd532ce5586cd389fa42ac491626aba23ba54c7d9997696` |
| EX-0168 | `56a8091e08f700500312f4fca75c9b7de651b2e3929d19d29e641f92ca0e19a8` |
| EX-0169 | `00c153bcdd594c8cf5ceb5988fbe4b0a32bb1d13b11b98ddbcba8c7c861a7a08` |
| EX-0172 | `52270f156fc73de5ad458354b195d1f9cd642f40244d13c762744d3bb7660620` |
| EX-0174 | `61b96d82c932abca1ab535e0aa717f9f9c6d2f668a14d53401fbd2a98284e604` |
| EX-0175 | `2b935705cf3c43eb64fd93aac0c26ec4c499d12d060b18d7fe675dab2559abdf` |

- Catalogue validation: 7 templates and 209 records; all 10 validation
  tests passed. Previously accepted material is unchanged. OI-048 has a
  catalogue disposition, not a new normative record or corpus.
- No Linux, stable 0.8, application-panic interception, concurrent dispatch,
  or external carrier integration verification is claimed.
