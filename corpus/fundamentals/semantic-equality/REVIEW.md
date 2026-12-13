# Verification and architectural review

OI-033 is proposed for author review. The examples are candidates and do not change compiler, stable release, or canonical gates.

## Pinned toolchain and semantics

- Okkama and Sparrow 0.9.0-dev built from [core commit `4d7d3201188505ccb114b58855b3ba0c000720f9`](https://github.com/Okkama-lang/okkama/commit/4d7d3201188505ccb114b58855b3ba0c000720f9); matching stdlib tree `c13fa7caaf18d862759b1a5b5f8ed8b664d03540`. Built in the pinned Rust workspace on macOS arm64 with rustc 1.97.1 (8bab26f4f 2026-07-14) using `RUSTFLAGS='--cfg okkama_release -C force-frame-pointers=yes' cargo build --release --locked -p okkama-cli -p sparrow-cli`.
- Local tool SHA-256: Okkama `33838890085147b59fb2eae294829cee1852f29eda544523c2fc79c2d3a24799`, Sparrow `190483262a475f3aed62e17f9b91c8c12290e1d40b818ee1d1d2bedcf2ef102b`.
- Consulted the [exact language reference](https://github.com/Okkama-lang/okkama/blob/4d7d3201188505ccb114b58855b3ba0c000720f9/docs/agents/language.md), including roles, structural comparison and operator dispatch, and the [pinned ordering implementation](https://github.com/Okkama-lang/okkama/blob/4d7d3201188505ccb114b58855b3ba0c000720f9/std/collections/ordering.ok). No custom structural equality or casts from role to concrete are assumed.
- The [replay](README.md) verifies source, compilation and bytecode, then exact outputs from source and bytecode under both Sparrow engines in ordinary mode. Expected compiler failures are separate from functional and behavioral counterexample variants.
