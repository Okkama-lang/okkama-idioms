# Verification and architectural review

This candidate corpus targets Okkama 0.9 development, where ordinary code can construct a role fake. The idiom text is accepted separately; this candidate replay does not advance the canonical gate.

Pinned source for replay: [Okkama develop at `4d7d3201188505ccb114b58855b3ba0c000720f9`](https://github.com/Okkama-lang/okkama/commit/4d7d3201188505ccb114b58855b3ba0c000720f9), including [the ordinary-mode fake change](https://github.com/Okkama-lang/okkama/commit/3c5ac74b86008e89fad3970e9ed22408a4664eed). Use Okkama and Sparrow built with `RUSTFLAGS='--cfg okkama_release -C force-frame-pointers=yes' cargo build --release --locked -p okkama-cli -p sparrow-cli` from that revision's Rust workspace, with the `std` tree from the same revision (Git tree `c13fa7caaf18d862759b1a5b5f8ed8b664d03540`).


## Replay evidence

- Platform: macOS arm64, `rustc 1.97.1 (8bab26f4f 2026-07-14)`. A fresh source archive of the pinned commit built Okkama and Sparrow 0.9.0-dev with the locked dependencies; this was not a published 0.10.0 or 0.8.x kit.
- Replay: 13 source checks, 13 bytecode builds and 13 Sparrow bytecode checks. Four ordinary runs per assembly (source and bytecode, JIT and interpreter): 48 positive exact-output passes and four intended behavioral rejections of the same compilable invalid fake. No `-t`, no unexpected stderr, no external payment operations.
- The two pinned core fixtures `L04.fakes.production-run` and `L03.stub.run-warns-fakes` also matched their original exit status, stdout and stderr through the same four execution paths. The second observes the fake-stub warning on ordinary launch. Core `ocs validate` passed; this is not a full core conformance run.
- Idioms: validator passed (7 templates and 122 records), all 10 validation tests passed and the diff has no whitespace errors.
- Shared consumer SHA-256: EX-0092 `e5ba59f29221fa4fd989a565dc4ddb65fe12d97007ce7715213e98785fb7e44a`; EX-0098 `5059824a042b68493852106cb85d5ddb37f3f3e6f30ea785ca85eff1a29a1dc6`; EX-0099 `74e3d87dd6dedd562a8d81763320f7bb908179fe5fc62c120f1b1df97fb9f829`.
- Replay binaries SHA-256 (locally built, for provenance): Okkama `33838890085147b59fb2eae294829cee1852f29eda544523c2fc79c2d3a24799`, Sparrow `190483262a475f3aed62e17f9b91c8c12290e1d40b818ee1d1d2bedcf2ef102b`.

Scope: deterministic sequential behavior on this exact development build, not stable-version compatibility, concurrent read-modify-write safety, crash durability, distributed consistency or performance.

## Independent review OI-IR-13

Reviewer: independent agent `fake_review` (not an implementer). Initial source revision: `412f795304586119c5592b993da31a99dc4c8a3d`. Corrected source revision independently reviewed and replayed from a fresh Git archive: `0782bcabcf9961e406a515abe2c46fc2bfdf36b5`. This follow-up commit records results only.

| Finding on the initial revision | Resolution verified on the corrected revision |
| --- | --- |
| EX-0091 could invalidate all sessions and still satisfy the oracle. | Invalidate Bo and recheck Ari's still-active token. The clear-all mutation fails. |
| EX-0092 could discard previous keys on save and still satisfy the oracle. | Reload A-41 after writing A-81. The replace-whole-map mutation fails. |
| EX-0099 could suppress a notice permanently and still satisfy the corrected oracle. | Re-enqueue and hand off 42 after draining the queue. The permanent-dedup mutation fails. |

The reviewer reproduced each compiling mutation in scratch: all three passed the initial oracle and failed the corrected oracle under both engines. None is committed. The independent corrected replay reproduced all 13 source/build/bytecode checks, 48 positive executions, four intended behavioral rejections, catalogue validation and 10 validation tests.

**Verdict:** no blockers for candidate review. The reviewer examined responsibility ownership and storage-independent consumers (EX-0091–0093); stock, retry and exact arithmetic rules (EX-0094–0096); and composition, compatibility and the observable counterexample (EX-0097–0099). This is not an author approval decision, canonical classification, or release certification.
