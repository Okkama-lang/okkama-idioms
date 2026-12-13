# Verification and architectural review

OI-036 is proposed for author review. The examples are candidates; this does not change the canonical or stable-release gate.

## Pinned toolchain

- Okkama and Sparrow 0.9.0-dev built at [core commit `4d7d3201188505ccb114b58855b3ba0c000720f9`](https://github.com/Okkama-lang/okkama/commit/4d7d3201188505ccb114b58855b3ba0c000720f9), including [production-mode role fakes](https://github.com/Okkama-lang/okkama/commit/3c5ac74b86008e89fad3970e9ed22408a4664eed). Matching stdlib: the same revision's `std` Git tree `c13fa7caaf18d862759b1a5b5f8ed8b664d03540`.
- On macOS arm64, rustc 1.97.1 (8bab26f4f 2026-07-14): `RUSTFLAGS='--cfg okkama_release -C force-frame-pointers=yes' cargo build --release --locked -p okkama-cli -p sparrow-cli`.
- SHA-256 of the local binaries: Okkama `33838890085147b59fb2eae294829cee1852f29eda544523c2fc79c2d3a24799`; Sparrow `190483262a475f3aed62e17f9b91c8c12290e1d40b818ee1d1d2bedcf2ef102b`.
- The [replay](README.md) checks source, builds and verifies bytecode, then executes from source and bytecode on both engines in ordinary mode. Fatal specimens retain source span/caret or Sparrow origin frame and run in fresh working directories. The runner removes only the scenario directory prefix from diagnostics.

## Implementation replay

- 15 scenarios; 26 source checks, 26 builds and 26 Sparrow bytecode checks. Across source/bytecode × JIT/interpreter: 68 exact positive outputs, 24 exact observations that reject compiling counterexamples, and 12 verified fatal executions. Each bad compiling alternative is checked against its shared positive oracle and its independently specified wrong observation; it does not pass by failing arbitrarily.
- EX-0125 has one exact compiler rejection: an ordinary reservation outcome is not an error enum and cannot be thrown on this pin. This is distinct from the executable examples comparing typed failures and legitimate alternatives.
- EX-0129 catches the expected input refusal in its conforming program. In the separate defect program the actual pricing invariant reports `Panic` at `Offer.payable`, exits 1, and does not run the broad `catch Error` or continuation.
- EX-0135 demonstrates justified `try!` on a program-owned encoded literal, not on external input. Turning the report resource's recoverable failure into `Panic` exits 1; the corresponding typed error preserves the caller's meaningful recovery.
- EX-0139's isolated defect exits 1 at `TicketFactory.issue` before any `dispatch.log` exists. The paired conforming process catches an ordinary courier-limit refusal and records the valid dispatch in the actual file, so the file check is a meaningful downstream effect observation.
- EX-0136 uses one physical consumer for the embedded fake, independent in-memory SQLite implementation and intentionally wrong fake. The consumer hash is `9be291e1e4d57b2bdce9377bc39574d37699ecee5e3dcf7fdaa509ef74cb91b4`. Healthy results alone cannot detect the fake silently changing unavailability to a miss.
- Catalogue validation checked 7 templates and 165 records. All 10 validation tests passed.

## Independent review OI-IR-18

Reviewer: `collab_review`, not an implementer. Exact reviewed source: `a1ac254b5dc7428eeb7eba19d6681ebfd22808c6`. A separate Git archive reproduced the complete pinned matrix, catalogue checks, ten unit tests, and diff check. This follow-up commit adds evidence only.

Eight disposable compiling semantic mutants were detected on all four execution routes:

| Case | Wrong behavior detected |
| --- | --- |
| EX-0125 | Admit a reservation while closed |
| EX-0128 | Accept a zero withdrawal |
| EX-0131 | Duplicate the financial effect despite the same receipt |
| EX-0133 | Collapse an unavailable balance to zero |
| EX-0134 | Erase a routing outage with `try?` |
| EX-0136 | Let a fake return a miss during an outage |
| EX-0137 | Submit payment before an already knowable refusal |
| EX-0138 | Propagate a plausible fallback tariff into both on-disk effects |

Three further compiling controls were run from source and bytecode in both engines. Converting the EX-0129 invariant panic into a typed refusal reaches the broad catch and `offer sent`. Removing the inappropriate EX-0135 `try!` allows the same stale-result recovery as the corrected run. Removing the EX-0139 tare guard continues, exits 0, and creates a real `dispatch.log` containing `400` and a newline. The intended fatal run instead exits 1 at the recorded origin and never creates the file. None of these temporary variants is committed.

**Verdict:** no blockers for author review. Verified effects and outcomes are limited to the environments and assumptions of the scenarios; the candidate corpus does not claim real financial effects, general transactionality, or canonical status.
