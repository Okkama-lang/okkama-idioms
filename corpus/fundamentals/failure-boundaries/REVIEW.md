# Verification and architectural review

The OI-038 text is accepted separately. All twelve examples are candidates; this replay does not change stable or canonical gates.

## Pinned toolchain

- Okkama and Sparrow 0.9.0-dev built from [core commit `4d7d3201188505ccb114b58855b3ba0c000720f9`](https://github.com/Okkama-lang/okkama/commit/4d7d3201188505ccb114b58855b3ba0c000720f9), including [ordinary-mode role fakes](https://github.com/Okkama-lang/okkama/commit/3c5ac74b86008e89fad3970e9ed22408a4664eed). Matching standard library is that pin's `std` Git tree `c13fa7caaf18d862759b1a5b5f8ed8b664d03540`.
- macOS arm64, rustc 1.97.1 (8bab26f4f 2026-07-14), `RUSTFLAGS='--cfg okkama_release -C force-frame-pointers=yes' cargo build --release --locked -p okkama-cli -p sparrow-cli` in the pinned Rust workspace.
- Local binaries SHA-256: Okkama `33838890085147b59fb2eae294829cee1852f29eda544523c2fc79c2d3a24799`, Sparrow `190483262a475f3aed62e17f9b91c8c12290e1d40b818ee1d1d2bedcf2ef102b`.
- [Replay](README.md) covers source checks, bytecode compilation and validation, then source and bytecode on JIT and interpreter without test mode. In exact stderr files only known source paths, the scenario directory prefix the standard-library directory prefix (`<stdlib>/`) and each isolated runtime working directory prefix (`<work>/`) are normalized; classification, diagnostic text, origin and frames remain.

## Implementation replay

- All twelve cases: 25 source checks, 25 builds and 25 Sparrow bytecode checks. Across source/bytecode × JIT/interpreter, 100 invocations: 48 exact positive outputs, 4 behavioral and 4 diagnostic counterexamples, 12 expected unhandled-error diagnostic exits, 20 deliberate nonzero CLI exits, and 12 exact fatal executions. The fatal fixtures are not classified as ordinary terminal refusals.
- EX-0142 translates a genuine SQLite `SQLITE_14` connection failure, preserves the original typed cause, and does not translate the separate `SQLITE_1` schema failure. EX-0143 uses the same physical catalogue adapter and consumer in both variants; the wrapper variant violates the shared primary-error criterion while exact stderr retains and checks its original cause chain.
- EX-0145 independently observes removal of the staging directory, preservation of the older publication on refusal, and subsequent reuse. EX-0146 triggers a real nonempty directory removal failure during unwind; the original error remains primary, and the secondary filesystem error retains its native cause. The remaining fragment and absent final publication are checked on disk after exit.
- EX-0149 retries only the fixed release obligation after a definite related refusal; it does not repeat technician setup. EX-0150 uses cooperative tasks with deterministic latches and observes cleanup after cancellation and preservation of independent completions. EX-0151 keeps one physical domain source for CLI and in-process HTTP-style adapters; no deployed server is implied.
- Catalogue validation checked 7 templates and 178 records, all 10 validation unit tests passed, and the diff has no whitespace errors.

## Independent review OI-IR-20

Reviewer: `collab_review`, independent of implementation. Reviewed source: `457c60f2c19d758e5b4ad80dbf6389238cbbf8b9`, replayed from a fresh Git archive on the pinned macOS arm64 kit. Full matrix and catalogue/unit-test counts matched. The reviewer checked scope against the base and found no changes to earlier idiom text or examples. This follow-up commit records evidence only.

Nine independent compiling regressions were rejected in all four runtime routes: inventing courier proof, allowing a contractually prohibited substitution, treating a database outage as absence, broad recovery after a denied handover, omitting real staging cleanup, duplicating an uncertain activation, labelling stale data current, compensating before the technician outcome is known, and misclassifying cancellation as refusal. These were isolated scratch mutations, not committed examples.

Three additional compiling diagnostic controls changed observations on all four routes. Detaching the EX-0142 translation from the active catch preserves its primary domain error, stdout and exit 1, but loses the real SQLite cause. Removing the EX-0146 defer leaves the original failure and exit status but loses both the release attempt and secondary diagnostic. In EX-0151, returning 0 with the unchanged public refusal message is rejected by the exact CLI status check.

**Verdict:** no blockers for author review. The verified cases do not assume application-wide transactions, arbitrary retry, general crash recovery, interruption-proof asynchronous cleanup, or a deployed HTTP server.

## Author review corrections (PR #41)

Only EX-0141, EX-0151 and their replay support changed. OI-038 and the ten accepted examples are unchanged. OI-IR-20 above remains tied to the earlier source revision.

- **Delivery terms:** an inconsistent response reproduced false acceptance in the old home-only offer. The corrected quote owns mode matching, delivery terms own customer authorization plus fee/tracking constraints, and the offer owns recovery on home unavailability only. Both requested modes are checked before a commercial quotation is produced. The exact fixture verifies home-only and pickup-permitted primary mismatches, a mismatched authorized pickup request, successful authorized substitution, and the unchanged unrelated-error/fee/tracking behavior and provider attempts.
- **CLI diagnostics:** the former offline command returned 75 and a generic public error but left no diagnostic file. The corrected command keeps distinct station, condition, provider partition and observation fields in one append-only JSON line. Replay independently reads the actual artifact after exit; all other CLI cases and both HTTP-style paths verify its absence. Public messages and statuses, HTTP outputs and fatal behavior remain unchanged. The fixture uses a writable local destination and proves ordinary process-exit observability, not crash durability.

The whole pinned replay passed again: 25 source/build/bytecode checks and 100 invocations (48 positive, 4 behavioral and 4 diagnostic counterexamples, 12 unhandled diagnostic exits, 20 deliberate terminal exits, 12 exact fatal executions). Catalogue validation checked 7 templates and 178 records, all ten unit tests passed, and the scoped diff has no whitespace errors.

### Independent follow-up OI-IR-21

Reviewer: `collab_review`, independent of implementation. Exact reviewed revision: `4ab2e9cbf0c10337ef32faa3409ce3d024ae025c`, reproduced from a fresh Git archive on the same pin. The entire matrix, catalogue, ten tests and whitespace check matched. Against `92dba7532ac464bda81d3d52ad25542e2f5bf569`, the reviewer confirmed scope, unchanged public/HTTP stdout and stderr oracles, and the original CLI fatal origin `Fleet.take` with only its final call-site frame shifted.

Omitting the mode check compiled but failed the independent delivery oracle on all four runtime routes. Independent CLI controls retained the old stderr and terminal status but omitted the outage file or wrote one for an ordinary booked refusal; replay rejected missing and unexpected files separately. Putting the provider detail on public stderr was rejected by the existing exact public oracle. The reviewer independently parsed the incident fields as structured JSON. No scratch changes are committed.

**Verdict:** no blockers for final author review. This follow-up commit records evidence only.
