# Verification and architectural review

The OI-036 text is accepted separately. The examples are candidates; this does not change the canonical or stable-release gate.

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

## Author review corrections (PR #39)

Only EX-0135 and EX-0139 and their replay support changed. OI-036 and the thirteen accepted scenarios are byte-for-byte unchanged. OI-IR-18 above applies to the earlier revision, not to this correction.

- **EX-0135:** a real built-in command help catalogue is shipped as JSON. The same entrypoint uses the pinned stdlib's `ParsedJson` to decode the whole catalogue before printing help rows. The valid catalogue renders two descriptions. A malformed bundled catalogue terminates at the precise `try!` assertion with the JSON parser diagnostic, before either row or the ready marker. This assertion is for a program-owned build artifact, not external input or deployment configuration. The external report counterexample, recovery and their oracles are unchanged.
- **EX-0139:** zero and negative external measurements throw a typed error carrying the rejected measurement during construction. The parcel combines its private reading with a trusted tare through behavior, rather than exposing the reading. Negative internal tare still panics at the calibration rule that owns it. The runner independently verifies no manifest file after the successful process that catches input failures, and after the fatal process. The original valid dispatch and catchable courier-limit oracle is unchanged.

Full pinned replay: 28 source checks, 28 builds, 28 bytecode checks; 72 exact positive outputs, 24 expected behavioral rejections, 16 exact fatal executions, and one exact compiler rejection. Catalogue validation checked 7 templates and 165 records; all 10 validation tests passed.

### Independent follow-up OI-IR-19

Reviewer: `collab_review`, not an implementer. Exact reviewed source: `be47b46a6994fe693a46725f8d3e2dfa3b290112`, replayed from a fresh Git archive on the same pin. Complete matrix and catalogue/unit checks matched. The reviewer compared the normative text, thirteen unchanged cases and manifest entries, both external-report variants and exact oracles/diagnostics, and the original valid dispatch output against `636e8032fb430a13d87e4d8dc7839560fd9ad228`. The runner only extends existing absent-path verification to nonfatal variants that explicitly request it.

- With only the malformed bundled data repaired in scratch, the same loader produced the correct normal help on all four routes. Separately, changing only the second entry's schema triggers a panic without printing even the first row. The two committed data variants share one `asserted.ok` (SHA-256 `3eb04ad120b622ab88789e6d47bb4a7edcba5c3e60f2eedc639406202b04ebf9`).
- The independent parcel controls produced observable failures in all four routes: omitting the tare guard writes a 400 g manifest; accepting every nonzero measurement writes 195 g from −5 g; replacing the typed input guard with bare confirm exits 1. An additional mutation preserving expected exit and stdout but writing after the typed catch creates two records in `dispatch.log`; replay specifically rejects the unexpected file. Scratch controls are not included.

**Verdict:** no blockers for final author review. This follow-up records evidence only.
