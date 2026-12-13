# Verification and architectural review

OI-036 is proposed for author review. The examples are candidates; this does not change the canonical or stable-release gate.

## Pinned toolchain

- Okkama and Sparrow 0.9.0-dev built at [core commit `4d7d3201188505ccb114b58855b3ba0c000720f9`](https://github.com/Okkama-lang/okkama/commit/4d7d3201188505ccb114b58855b3ba0c000720f9), including [production-mode role fakes](https://github.com/Okkama-lang/okkama/commit/3c5ac74b86008e89fad3970e9ed22408a4664eed). Matching stdlib: the same revision's `std` Git tree `c13fa7caaf18d862759b1a5b5f8ed8b664d03540`.
- On macOS arm64, rustc 1.97.1 (8bab26f4f 2026-07-14): `RUSTFLAGS='--cfg okkama_release -C force-frame-pointers=yes' cargo build --release --locked -p okkama-cli -p sparrow-cli`.
- SHA-256 of the local binaries: Okkama `33838890085147b59fb2eae294829cee1852f29eda544523c2fc79c2d3a24799`; Sparrow `190483262a475f3aed62e17f9b91c8c12290e1d40b818ee1d1d2bedcf2ef102b`.
- The [replay](README.md) checks source, builds and verifies bytecode, then executes from source and bytecode on both engines in ordinary mode. Fatal specimens retain source span/caret or Sparrow origin frame and run in fresh working directories. The runner removes only the scenario directory prefix from diagnostics.
