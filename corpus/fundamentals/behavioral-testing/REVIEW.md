# Verification and architectural review

OI-061 was proposed at the initial review revision; see the [catalogue](../../../idioms/README.md) for its current status. The ten examples are candidates.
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
- 13 disposable compiling controls also passed source checks, compilation
  and bytecode verification. All 52 native negative runs failed with exit 1,
  the expected named test failures and exact assertion details in the
  [manifest](replay.json); other tests in each suite still passed. A missing
  typed failure is reported by the native `test.throws` assertion as a test
  panic, not as a catchable domain failure or an application panic test.
- In all, 29 test artifact builds, 116 suite executions and 380 named native
  test outcomes; the separate entry-point probe also verified ordinary
  `main` versus test discovery for source and bytecode in both engines.
  The source runner produced native JSON; the pinned bytecode runner
  produced human-readable named reports. No bytecode JSON route was used.
- Six pairs used physically shared, unchanged test files:

| Case | Shared `tests.ok` SHA-256 |
| --- | --- |
| EX-0167 | `0b7ae4135c97d8750fd532ce5586cd389fa42ac491626aba23ba54c7d9997696` |
| EX-0168 | `a8401e20e00193deed7a62e2b06ca520e884935a3f8ab5ebd908219eb7273c48` |
| EX-0169 | `00c153bcdd594c8cf5ceb5988fbe4b0a32bb1d13b11b98ddbcba8c7c861a7a08` |
| EX-0172 | `52270f156fc73de5ad458354b195d1f9cd642f40244d13c762744d3bb7660620` |
| EX-0174 | `14dc97742baa17fcdfa0e3428f87e9b0e31803f7210586caae15cbafe6c40862` |
| EX-0175 | `2b935705cf3c43eb64fd93aac0c26ec4c499d12d060b18d7fe675dab2559abdf` |

- Catalogue validation: 7 templates and 209 records; all 10 validation
  tests passed. Previously accepted material is unchanged. OI-048 has a
  catalogue disposition, not a new normative record or corpus.
- No Linux, stable 0.8, application-panic interception, concurrent dispatch,
  or external carrier integration verification is claimed.

## Independent review OI-IR-24

Reviewer: `collab_review`, not an implementer. Reviewed source revision:
`5ad6a79c2a2992baf9b6856a4e177a3ed62f4caa`. From a fresh Git archive,
the reviewer reproduced 29 source/build/bytecode checks, 116 native suite
runs (64 positive and 52 intentionally negative), 380 named outcomes, the
ordinary-versus-test entry-point probe, all six shared-source hashes,
catalogue validation and all ten validation tests. This follow-up records
review evidence only.

- EX-0174: the initial comparison included a redundant duplicate read/check
  in the desk. Both corrected versions leave the uniqueness rule at the
  register's write boundary. The desk uses a read-after-write receipt in one
  version and a receipt from the write in the other. The unchanged native
  suite checks both a receipt and the independent dispatch destination. A
  missing write fails despite a plausible receipt; an independent compiling
  control with a real write but a wrong receipt failed the receipt assertions
  in all four routes.
- EX-0168: initial checks missed a weakened hidden seating invariant. The
  revised shared suite checks a zero-seat workshop through public construction,
  and a compiling control now fails on the missing typed refusal.
- Additional independent compiling controls incorrectly reported an EX-0170
  error payload and changed an EX-0171 successor's ticket identity. The
  corresponding native tests detected both on all four routes.

**Verdict:** no blockers for author review. This does not accept the idiom,
promote the examples, or extend the pinned test evidence beyond its scope.
