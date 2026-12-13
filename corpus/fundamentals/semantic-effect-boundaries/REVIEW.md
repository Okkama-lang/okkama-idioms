# Verification and architectural review

The OI-055 text is accepted separately. The examples are candidates. This replay neither verifies stable-toolchain compatibility nor changes the canonical gate.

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

## Author review correction: publication identity

Only EX-0123's source, oracle and explanation changed. The OI-055 text and eight accepted examples are byte-for-byte unchanged. The original OI-IR-16 remains evidence for its earlier source revision.

Against the pre-correction source, isolated reproductions showed both a wrong key and changed content obtaining false completion, and a pending journal allowing publication of a different key. The journal now stores one binding of key, immutable edition and lifecycle. Status, intent registration and confirmation all check the same binding; the coordinator cannot act on an unscoped phase. Neither a pending nor a completed mismatch contacts the outlet. A new instance with the same key and exact text replays completion without a lookup or submission. A separate local journal still cannot bypass the outlet's independent key/content rule.

The older acknowledgement-loss, unavailable-observation, definite pre-write rejection, reconciliation and single-submission checks still pass. The pinned full matrix passed: 11 source checks, 11 builds, 11 bytecode checks, 36 exact positive outputs, 8 expected behavioral rejections, and 1 exact compiler rejection. Catalogue validation checked 7 templates and 149 records; all 10 unit tests passed.

### Independent follow-up OI-IR-17

Reviewer: `collab_review`, independent of implementation. Exact corrected source: `ac7ee7022a4bf3978701b512a9e698250fd6df90`. From a fresh Git archive the reviewer reproduced the full pinned matrix, catalogue and unit tests, and independently confirmed that the correction touched only the EX-0123 source, oracle and case documentation. This follow-up commit records evidence only.

Four independent scratch regressions compiled and passed Sparrow verification, then failed the behavioral checks on all four runtime routes: return completion before validating binding, return pending before validating binding, validate only the key, and validate only the content. The controls detected false results or unexpected effects even when the provider's own validation stayed active. None is committed.

**Verdict:** no blockers for final author review on the corrected revision. The only remote submission is still the original publication. This does not introduce new persistence, concurrency or transactional guarantees.
