# Verification and architectural review

OI-038 is proposed for author review. All twelve examples are candidates; this replay does not change stable or canonical gates.

## Pinned toolchain

- Okkama and Sparrow 0.9.0-dev built from [core commit `4d7d3201188505ccb114b58855b3ba0c000720f9`](https://github.com/Okkama-lang/okkama/commit/4d7d3201188505ccb114b58855b3ba0c000720f9), including [ordinary-mode role fakes](https://github.com/Okkama-lang/okkama/commit/3c5ac74b86008e89fad3970e9ed22408a4664eed). Matching standard library is that pin's `std` Git tree `c13fa7caaf18d862759b1a5b5f8ed8b664d03540`.
- macOS arm64, rustc 1.97.1 (8bab26f4f 2026-07-14), `RUSTFLAGS='--cfg okkama_release -C force-frame-pointers=yes' cargo build --release --locked -p okkama-cli -p sparrow-cli` in the pinned Rust workspace.
- Local binaries SHA-256: Okkama `33838890085147b59fb2eae294829cee1852f29eda544523c2fc79c2d3a24799`, Sparrow `190483262a475f3aed62e17f9b91c8c12290e1d40b818ee1d1d2bedcf2ef102b`.
- [Replay](README.md) covers source checks, bytecode compilation and validation, then source and bytecode on JIT and interpreter without test mode. In exact stderr files only known source paths, the scenario directory prefix the standard-library directory prefix (`<stdlib>/`) and each isolated runtime working directory prefix (`<work>/`) are normalized; classification, diagnostic text, origin and frames remain.
