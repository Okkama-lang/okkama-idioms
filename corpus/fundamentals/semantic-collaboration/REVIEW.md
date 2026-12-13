# Verification and architectural review

This corpus is proposed for author review. All examples are candidates. It does not change the stable release or canonical gate.

## Pinned replay

- Compiler and Sparrow: Okkama 0.9.0-dev, built from [core commit `4d7d3201188505ccb114b58855b3ba0c000720f9`](https://github.com/Okkama-lang/okkama/commit/4d7d3201188505ccb114b58855b3ba0c000720f9), including [ordinary-mode role fakes](https://github.com/Okkama-lang/okkama/commit/3c5ac74b86008e89fad3970e9ed22408a4664eed). Standard library: the same commit's `std` tree, Git tree `c13fa7caaf18d862759b1a5b5f8ed8b664d03540`.
- Build from the pinned Rust workspace: `RUSTFLAGS='--cfg okkama_release -C force-frame-pointers=yes' cargo build --release --locked -p okkama-cli -p sparrow-cli`. Tested on macOS arm64 with rustc 1.97.1 (8bab26f4f 2026-07-14).
- Local tool SHA-256: Okkama `33838890085147b59fb2eae294829cee1852f29eda544523c2fc79c2d3a24799`; Sparrow `190483262a475f3aed62e17f9b91c8c12290e1d40b818ee1d1d2bedcf2ef102b`.
- Replay through the [documented command](README.md): source checks, bytecode builds and verifier, then exact stdout with no stderr from source and bytecode through both Sparrow engines. No `-t`. Build, check and runtime claims refer to this pinned development build, not to a published stable SDK.
