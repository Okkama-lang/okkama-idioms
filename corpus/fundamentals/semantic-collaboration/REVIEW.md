# Verification and architectural review

This corpus is proposed for author review. All examples are candidates. It does not change the stable release or canonical gate.

## Pinned replay

- Compiler and Sparrow: Okkama 0.9.0-dev, built from [core commit `4d7d3201188505ccb114b58855b3ba0c000720f9`](https://github.com/Okkama-lang/okkama/commit/4d7d3201188505ccb114b58855b3ba0c000720f9), including [ordinary-mode role fakes](https://github.com/Okkama-lang/okkama/commit/3c5ac74b86008e89fad3970e9ed22408a4664eed). Standard library: the same commit's `std` tree, Git tree `c13fa7caaf18d862759b1a5b5f8ed8b664d03540`.
- Build from the pinned Rust workspace: `RUSTFLAGS='--cfg okkama_release -C force-frame-pointers=yes' cargo build --release --locked -p okkama-cli -p sparrow-cli`. Tested on macOS arm64 with rustc 1.97.1 (8bab26f4f 2026-07-14).
- Local tool SHA-256: Okkama `33838890085147b59fb2eae294829cee1852f29eda544523c2fc79c2d3a24799`; Sparrow `190483262a475f3aed62e17f9b91c8c12290e1d40b818ee1d1d2bedcf2ef102b`.
- Replay through the [documented command](README.md): source checks, bytecode builds and verifier, then exact stdout with no stderr from source and bytecode through both Sparrow engines. No `-t`. Build, check and runtime claims refer to this pinned development build, not to a published stable SDK.

## Implementation replay

- 18 source checks, 18 builds, 18 bytecode checks; 72 functional replays comprising 88 exact-output process invocations. EX-0112 runs five separate processes per entry point/engine combination with isolated pairs of SQLite files.
- EX-0104 exited 1 with exactly the path-normalized [expected successor-consumption diagnostic](interrupted-collaboration/rejected.txt). In the positive scenario a mismatched receipt produces no posting, a lost acknowledgement leaves the order open despite a committed posting, and retry produces one posting in total.
- EX-0100 shares `document.ok` (SHA-256 `51c7df789402b18218f01ecd543225423949d7216ea9ac7e5b53aacdbddb6a72`). EX-0115 shares one physical `consumer.ok` (SHA-256 `d67fff1a64fd3af53eebe8b9d5db5de66ad80cf8bf5d946f86be8b3044369b07`) and one oracle across both assemblies.
- The catalogue validator checked 7 templates and 139 records. All 10 validation unit tests passed.
- Two integration controls compiled and passed bytecode verification, but failed the independent output oracles in both engines: releasing stock on unknown payment (EX-0103: held stock 0 rather than 3), and committing instead of rolling back after the SQLite trigger rejected credit (EX-0108: 46/45, total 91 instead of 55/45, total 100). The controls were scratch-only.

The corpus verifies deterministic behavior under the conditions named in each scenario. A successful match does not establish concurrent safety, a common transaction for external effects, exactly-once transport, recovery across all crash windows, or stable-toolchain compatibility.

## Independent review OI-IR-14

Reviewer: `collab_review`, independent of the implementers. Exact reviewed source: `ef562d9e5ef45b756860cec65bf5af067f0cfe23`. The reviewer used a fresh Git archive, inspected responsibility ownership and limitations in all sixteen scenarios, then repeated the full replay, catalogue validation, ten unit tests, and diff check. Results matched the 18 checks/builds/bytecode verifications, 88 process outputs, and exact compiler rejection above. This follow-up commit records review evidence only.

Exploratory review called out two ownership risks before the freeze: the shipment resource should not invent a carrier waybill (EX-0105), and the persistent process's save/submit/recover policy should not live in `main` (EX-0112). The reviewed source gives remote booking identity to the carrier, gives local confirmation storage to the shipment resource, and gives journal-before-submit and observe-before-complete ordering to `Procurement`. This also keeps a repeat of the original approval from regressing a confirmed record.

The reviewer independently built eight disposable semantic controls. Each was rejected by the scenario oracle or exited unexpectedly in all four source/bytecode × JIT/interpreter routes:

| Case | Deliberately wrong change |
| --- | --- |
| EX-0101 | Use gross rather than net goods when deciding delivery charges |
| EX-0103 | Charge despite insufficient stock |
| EX-0104 | Post before validating the receipt |
| EX-0108 | Commit the partial debit after credit failure |
| EX-0112 | Record the pending process under the wrong identity, breaking fresh-process resume |
| EX-0113 | Discard the paid checkpoint |
| EX-0114 | Remove the shared authorization check |
| EX-0115 | Treat an unclassified gateway reply as a definitive decline |

**Verdict:** no blockers for author review on that revision. This is not author acceptance or canonical certification.

## Author review corrections (PR #35)

The correction changes only EX-0105, EX-0106, EX-0107, EX-0110, EX-0111, and EX-0115 plus their replay/evidence. The OI-065 text and all ten accepted scenarios are byte-for-byte unchanged. The EX-0115 shared consumer and oracle are also unchanged. OI-IR-14 above applies to the earlier revision only.

- **Contracts:** delivery, refund, payment and grant operations no longer expose test observations to their consumers. Hidden fixtures and the harness observe calls and effects separately; EX-0105 and EX-0107 retain their exact output oracles.
- **Cancellation:** a missing reference stays missing. A definite save rejection after the refund and release leaves the stored order open. Resuming closes it with the same independently observed counts of three refund effects and five warehouse movements; replays do not create a second effect for the interrupted order.
- **Derived values:** Overview derives attention from the supplied observations. ClosingStatement derives profit using the unchanged earnings, refund and cost policy. Both caps project established fields. Two exact compiler fixtures disallow specifying a contradictory derived field; the same calls with the forged argument dropped are legal.
- **Contribution:** SalesReceipt establishes the 25-cent cost adjustment. The cap only exposes the result; the original and refactored programs still produce the same output using the same physical consumer.

The full pinned matrix passed: 18 source checks, 18 builds, 18 bytecode checks, 72 functional replays (88 exact-output executions), and 3 exact compiler rejections, including the unchanged EX-0104 fixture. Catalogue validation checked 139 records and 7 templates; all 10 validation tests passed.

### Independent follow-up OI-IR-15

Reviewer: `collab_review`, not an implementer. Exact reviewed source: `81ddb4d21df0865b0e00e225914e521042187cf0`. In a fresh Git archive the reviewer reproduced the complete matrix, all three diagnostics, catalogue validation, ten unit tests and whitespace check. The reviewer checked the diff against the pre-correction PR head `009e5b9fa7d20afdcdb32f1818371606064b7cee`, including the unchanged normative files and ten accepted scenarios. Removing only the forged named argument from each new rejection specimen allowed that constructor call to compile.

Eight compiling scratch changes were caught in all four runtime routes: an extra carrier creation returning the same waybill; a duplicate refund with the same success result; a duplicate warehouse movement without changing final reservation state; a duplicate debit; a duplicate grant; flagging a settled balance; calculating profit from cash rather than revenue; and using the wrong contribution cost. This checks that the oracles still detect duplicated effects even where the public result is unchanged. None of the altered sources is included.

**Verdict:** no blockers for final author review. This follow-up records evidence only. The cancellation fixture verifies sequential continuation after a known pre-write rejection, not unknown-commit recovery or atomicity across resources.
