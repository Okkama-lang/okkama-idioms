# Verification and architectural review

OI-033 was proposed at the initial review revision; see the [catalogue](../../../idioms/README.md) for its current status. The examples are candidates and do not change compiler, stable release, or canonical gates.

## Pinned toolchain and semantics

- Okkama and Sparrow 0.9.0-dev built from [core commit `4d7d3201188505ccb114b58855b3ba0c000720f9`](https://github.com/Okkama-lang/okkama/commit/4d7d3201188505ccb114b58855b3ba0c000720f9); matching stdlib tree `c13fa7caaf18d862759b1a5b5f8ed8b664d03540`. Built in the pinned Rust workspace on macOS arm64 with rustc 1.97.1 (8bab26f4f 2026-07-14) using `RUSTFLAGS='--cfg okkama_release -C force-frame-pointers=yes' cargo build --release --locked -p okkama-cli -p sparrow-cli`.
- Local tool SHA-256: Okkama `33838890085147b59fb2eae294829cee1852f29eda544523c2fc79c2d3a24799`, Sparrow `190483262a475f3aed62e17f9b91c8c12290e1d40b818ee1d1d2bedcf2ef102b`.
- Consulted the [exact language reference](https://github.com/Okkama-lang/okkama/blob/4d7d3201188505ccb114b58855b3ba0c000720f9/docs/agents/language.md), including roles, structural comparison and operator dispatch, and the [pinned ordering implementation](https://github.com/Okkama-lang/okkama/blob/4d7d3201188505ccb114b58855b3ba0c000720f9/std/collections/ordering.ok). No custom structural equality or casts from role to concrete are assumed.
- The [replay](README.md) verifies source, compilation and bytecode, then exact outputs from source and bytecode under both Sparrow engines in ordinary mode. Expected compiler failures are separate from functional and behavioral counterexample variants.

## Implementation replay

- All fourteen scenarios: 17 source checks, 17 builds, 17 bytecode checks; 56 exact positive executions and 12 executions of compiling counterexamples across source/bytecode and JIT/interpreter. Each wrong run must disagree with the shared positive oracle and match the independently predicted wrong result. Nine compiler rejections match the entire path-normalized diagnostic and exit 1.
- The rejections cover unrelated concrete types (EX-0152), a named cap (EX-0155), a role directly (EX-0160), three structures holding roles (EX-0161), and three role-bearing ADT comparisons (EX-0162). Explicit payload-free tag comparison remains valid. A bound `none` variable does not request the constructor-explicit rule, and a payload-bearing role constructor cannot be used to bypass its payload restriction on this pin.
- EX-0154/0155 share one physical canonical length model. EX-0155's audit object nevertheless preserves its original unit and exact magnitude; a genuine common quantity comparison does not falsify the recording. EX-0158 distinguishes the same total owed from correct assignment of that total to two different customers.
- EX-0163 compares resource addresses only within the fixture's authoritative inventory and verifies a real receipt changes one location, not another. EX-0164 checks that confusing state membership with logical identity consumes a real allocation slot; EX-0165 shows tied landed-price rank must not discard the only quotation satisfying a deadline.
- The catalogue validator checked 7 templates and 198 records; all 10 validation tests passed. No accepted idiom text or earlier case was modified.

## Independent review OI-IR-22

Reviewer: `collab_review`, not an implementer. Exact reviewed revision: `6759c630db754608ab402f945820cfc902b289b2`, replayed from a fresh Git archive on the pinned macOS arm64 kit. The reviewer reproduced the full 17-build, 68-execution, nine-compiler-rejection matrix, catalogue validation, ten unit tests and whitespace check. The diff is limited to the new idiom, its fourteen cases and replay support, and catalogue links. This follow-up records evidence only.

Nine disposable wrong implementations compiled and passed bytecode verification. All were detected in all four execution routes:

| Case | Wrong behavior detected |
| --- | --- |
| EX-0154 | Omit centimeter scaling and diverge from the canonical quantity |
| EX-0155 | Erase the original audit representation while retaining the physical setting |
| EX-0157 | Drop merchant scope and notify pickup for a different merchant's order |
| EX-0158 | Deduplicate obligations by shared renewal terms |
| EX-0159 | Accept substitution with a shortened warranty |
| EX-0162 | Suppress a revised tracking notice by comparing only tags |
| EX-0163 | Ignore warehouse namespace and combine unrelated replenishments |
| EX-0164 | Use structural membership when revising a dock allocation by identity |
| EX-0165 | Collapse tied price keys and lose the viable purchase option |

**Verdict:** no blockers for author review. Cases checked the single stock authority's scope, intentional snapshot and audit data, representation-only caps, and stable tie preservation of the pinned ordering API. This does not introduce a universal equality policy or certify canonical status.

## Author review correction: inventory authority

Only EX-0163's source, fixed oracle and explanation changed. The normative OI-033 text, all thirteen accepted cases, and the replay manifest are unchanged. OI-IR-22 remains tied to the earlier source revision.

The old implementation gave a false identity match for independently backed inventories with the same warehouse and bin. The corrected address contains the logical stock-book authority as well as warehouse and bin. The two names resolve to separate, fixed SQLite databases in the provisioned fixture directory; callers cannot attach an arbitrary database to a name. Separately constructed handles for retail resolve to the same backing without comparing their instances or underlying connections. A receipt through one retail handle changes the shared stock from four to seven, while the previous snapshot stays four. The same warehouse and bin in wholesale has an equal initial observation but a different identity and stays at four, as do the separate warehouse and neighbouring retail bin.

A separate read-only SQLite client reopened both database files after the program exited and verified all six rows. Retail north A-01 alone was seven; all other rows across both files remained four.

Full pinned replay passed again: 17 source/build/bytecode checks, 56 exact positive executions, 12 behavioral counterexamples and 9 exact compiler rejections. Catalogue validation checked 7 templates and 198 records; all ten tests passed. The comparison scope is the application configured to use that fixture directory, not a cross-deployment identity or transactional snapshot guarantee.

### Independent follow-up OI-IR-23

Reviewer: `collab_review`, independent of implementation. Reviewed source: `5df81336b690f6e0a85822eac7d0f0aaedca0cc9`. A fresh Git archive reproduced the complete pinned matrix, validator, ten tests and whitespace checks. The diff changes only the EX-0163 explanation, source and oracle prior to this evidence-only commit.

Two separate compiling controls failed the exact behavioral oracle in all four routes: omit only the inventory authority from the comparison, and retain the intended receipt but also change a sibling bin. The reviewer checked that independent retail handles share the actual database update, that the initial snapshot survives, and that equal coordinates in wholesale resolve to a different backing. No scratch changes are committed.

**Verdict:** no blockers for final author review.
