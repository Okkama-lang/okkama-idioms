# Verification and architectural review

OI-055 is proposed for author review. The examples are candidates. This replay neither verifies stable-toolchain compatibility nor changes the canonical gate.

## Pinned toolchain

- Source: [Okkama develop `4d7d3201188505ccb114b58855b3ba0c000720f9`](https://github.com/Okkama-lang/okkama/commit/4d7d3201188505ccb114b58855b3ba0c000720f9), including [ordinary-mode role fakes](https://github.com/Okkama-lang/okkama/commit/3c5ac74b86008e89fad3970e9ed22408a4664eed). The Okkama and Sparrow binaries are both 0.9.0-dev; stdlib is the same revision's `std` Git tree `c13fa7caaf18d862759b1a5b5f8ed8b664d03540`.
- Built in the pinned Rust workspace on macOS arm64 with rustc 1.97.1 (8bab26f4f 2026-07-14): `RUSTFLAGS='--cfg okkama_release -C force-frame-pointers=yes' cargo build --release --locked -p okkama-cli -p sparrow-cli`.
- Local SHA-256: Okkama `33838890085147b59fb2eae294829cee1852f29eda544523c2fc79c2d3a24799`; Sparrow `190483262a475f3aed62e17f9b91c8c12290e1d40b818ee1d1d2bedcf2ef102b`.
- The [replay instructions](README.md) check source, compile and verify bytecode, and execute from both source and compiled bytecode with the JIT and interpreter. No test-mode flags or published 0.8/0.10 compatibility are implied.

## Implementation replay

- All nine candidate scenarios: 11 source checks, 11 builds and 11 bytecode checks. The four routes (source/bytecode × JIT/interpreter) produced 36 exact positive matches and 8 verified disagreements with the shared positive oracles. Each compiling bad executable also matched its independently specified wrong result, not merely any failure.
- EX-0118 direct access to the admission resource's private Atomic is rejected with exit 1 and the exact [semantic diagnostic](encapsulated-admission/reject-private.txt). EX-0124 is a separate case: the pinned compiler allows the computed cap field to call a retained collaborator, and replay verifies the resulting extra acquisitions. That is methodological evidence, not an invented cap diagnostic.
- EX-0119 physically shares `scenario.ok` (SHA-256 `736a83dac21bfc2cc5d549b2da5b1e5ac73c735fffd2d507b91a3a3fcc39bea8`). Ten extra complete focused runs kept the same independent results: two grants for unconditional replacement, one grant for conditional replacement. The test schedules two cooperative tasks at a barrier, not OS threads.
- EX-0122 uses a real SQLite transaction; the trigger witnesses the changed stock inside the transaction before rejecting the log insert. Both persisted observations survive confirmed rollback and the next transaction succeeds. Handling an indeterminate commit is shown but that outcome was not injected.
- EX-0124 shares `model.ok` (SHA-256 `7262e51c7e7c93ca3cf0c7907ed0afeb66bfbbb4bc22c13283df73194f7d9f3b`); both implementations use the same formatter and scenario oracle. In the corrected variant one observation serves both formats, even though the resource changes and becomes unavailable.
- Catalogue validation checked 7 templates and 149 records; all 10 validation unit tests passed. No stable gate, unrelated corpus, compiler, or runtime was changed.

## Independent review OI-IR-16

Reviewer: `collab_review`, not an implementer. Reviewed source: `77f3832a932ba6cb69364dd99e2ed9e36a0ce454`. From a fresh Git archive, the reviewer reproduced all 11 source, build and bytecode checks, 36 positive outputs, 8 intended behavioral rejections, the exact private-field diagnostic, catalogue validation, and all 10 unit tests. The follow-up commit records evidence only.

Nine disposable wrong implementations passed compilation and bytecode verification, then failed the corresponding oracle in all four runtime routes:

| Example | Wrong change detected |
| --- | --- |
| EX-0116 | Drain an unrelated bin |
| EX-0117 | Apply a plan before validating the active subscription's constraints |
| EX-0118 | Admit beyond capacity |
| EX-0119 | Remove the conditional replacement |
| EX-0120 | Report unavailable stock observation as missing |
| EX-0121 | Treat the exact expiration instant as still valid |
| EX-0122 | Commit the changed stock after the movement log insert fails |
| EX-0123 | Submit again despite observing the existing external publication |
| EX-0124 | Reacquire for JSON rather than format the captured observation |

**Verdict:** no blockers for author review. Review confirmed the concurrency, storage, and representation claims within the documented boundaries. It does not establish OS-thread safety, general crash recovery, cross-resource atomicity, canonical classification, or author approval.
