# Verification and architectural review

OI-055 is proposed for author review. The examples are candidates. This replay neither verifies stable-toolchain compatibility nor changes the canonical gate.

## Pinned toolchain

- Source: [Okkama develop `4d7d3201188505ccb114b58855b3ba0c000720f9`](https://github.com/Okkama-lang/okkama/commit/4d7d3201188505ccb114b58855b3ba0c000720f9), including [ordinary-mode role fakes](https://github.com/Okkama-lang/okkama/commit/3c5ac74b86008e89fad3970e9ed22408a4664eed). The Okkama and Sparrow binaries are both 0.9.0-dev; stdlib is the same revision's `std` Git tree `c13fa7caaf18d862759b1a5b5f8ed8b664d03540`.
- Built in the pinned Rust workspace on macOS arm64 with rustc 1.97.1 (8bab26f4f 2026-07-14): `RUSTFLAGS='--cfg okkama_release -C force-frame-pointers=yes' cargo build --release --locked -p okkama-cli -p sparrow-cli`.
- Local SHA-256: Okkama `33838890085147b59fb2eae294829cee1852f29eda544523c2fc79c2d3a24799`; Sparrow `190483262a475f3aed62e17f9b91c8c12290e1d40b818ee1d1d2bedcf2ef102b`.
- The [replay instructions](README.md) check source, compile and verify bytecode, and execute from both source and compiled bytecode with the JIT and interpreter. No test-mode flags or published 0.8/0.10 compatibility are implied.
