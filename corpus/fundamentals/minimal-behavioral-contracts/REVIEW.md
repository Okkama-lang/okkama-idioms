# OI-013 candidate verification and independent review

> Current disposition and replay counts: [author-side corrections and independent re-review](#author-side-corrections-and-independent-re-review-oi-ir-08). The original review is retained below for traceability.

**Reviewed implementation:** [c43619d84956362778e3afcf8a4c9a563b0d67da](https://github.com/Okkama-lang/okkama-idioms/commit/c43619d84956362778e3afcf8a4c9a563b0d67da). This record is separate from that implementation revision. It does not authorize canonical classification.

## Replay results

Each run used official macOS arm64 Okkama and Sparrow from the same release archive, with its bundled standard library set explicitly (and the bundled `VERSION` checked), on macOS 27.2.1 arm64 without ICU. Archive hashes and exact commands are in [the index](README.md#reproduce).

| Release | Source checks | Builds | Bytecode checks | Exact stdout (JIT / interpreter) | Intended semantic rejections |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0.7.4 | 21 | 21 | 21 | 21 / 21 | 11 |
| 0.7.5 | 21 | 21 | 21 | 21 / 21 | 11 |

[The manifest](replay.json) records the complete source assemblies, the fixed oracles and the diagnostic anchors. The repository catalogue validator reported 7 templates and 77 records; all 10 validation unit tests passed. The repository CI validates documentation/metadata; it is not the compiler replay above. Linux compiler replay, 0.8 compiler replay and benchmarks were not performed.

## What the evidence establishes

- EX-0054–57: a concrete call remains available to the legitimate publisher, not to a preview that receives the single-implementation role; removing the role from the square does not remove its invariant or area behavior. Different consumers get different views of the same transport pass. Subsequent operation outcomes show that successors are not mutable aliases. Three bulletin configurations preserve one consumer fixture while contrasting a universal role, duplicated rendering contracts, and a shared role with justified review overlap.
- EX-0058–60: the “53/2 cm²” trace is intentionally wrong; the independent physical estimate is 41/2 cm² and image area is 6 px², not another physical term. A semantically compatible panel with a matching signature still needs explicit nominal conformance. For quota, the public construction and permission inquiry are unchanged; role usage does not prove that the private refactor required a role. For previews, the exact same publication probe succeeds with the concrete result and fails with the narrowed inferred result, despite identical ordinary rendering. The editor retains an independently justified full concrete result.
- EX-0061–63: chain through inferred successors, then separately exercise original and intermediate capacity. Compiler rejections distinguish initial narrowing, narrowing of the inferred successor, and attempted concrete recovery. A session owns its allowance, an account owns credit validation and capacity, and the successor preserves the evolved collaborator. The fixture from an already narrowed account succeeds with the narrowed constructor and is rejected with the old concrete one. In the workshop lifecycle, editing is a successor; submission and decisions construct different domain objects. Only review is narrowed: the independent intake action remains on a concrete submitted reference, and the approved/rejected results intentionally expose their complete contracts.
- Preparation probes on both kits: a cap can be selected on the concrete owner, but not through its role-typed reference. An ordinary action that declares a concrete return did not satisfy the exercised role-return requirement; the explicit role result did. This does not contradict the tested concrete successor satisfying a role-declared successor result. These observations are not promises about other versions, generic variance, parallel execution, security, or global revocation.

### Shared physical inputs

| Cases | Source | SHA-256 |
| --- | --- | --- |
| EX-0057 | `consumer.ok` | `f3c0ca2216d7c86781df46da5bfae8f8e9e6d45a0a41095f5632a99b6383fd5e` |
| EX-0059 | `consumer.ok` | `ecc47972d59e3bcc7ad4539be42af7f1c25a94093d576ec676a7f8b37f281309` |
| EX-0060 | `consumer.ok` | `05eb94b98ae0eb9264506edd5eb15e83bc83a510821379ab563517165faeeaf6` |
| EX-0062 | `consumer.ok` | `8b473260486aa630e19b55274660a3a4165427723a736ea9b2024d0a076ead5d` |
| EX-0061, EX-0062 | `account.ok` | `77ae09c06353ba4919f45a291dc3828215a6eba56832886e278ed590b12fd676` |

### Targeted temporary controls

Twelve temporary faulty variants were detected on both candidate versions and both Sparrow engines with fixed expectations: missing publication guard, wrong square area, admitted zero tile side, increased transfer capacity, inverted sign-off decision, wrong physical area, admitted zero physical side, strict quota boundary, removed account capacity guard, removed session allowance, crediting the wrong contribution amount and losing the approved proposal. These checks measure oracle sensitivity, not interface quality. Temporary source-level controls separately changed publication reachability, nominal participation, quota-role method agreement, the stored collaborator interface and the review result interface. In particular, adding `does PhysicalArea` fixed the semantically compatible panel but would not make square pixels additive to physical area. No temporary variant is committed.

## Independent architectural review

**Reviewer:** OI-IR-07, independent Okkama Idioms reviewer who did not author or edit the examples. **Disposition:** no blocking findings; retain all ten as candidates. The reviewer replayed a fresh Git archive of the exact implementation above, with independently checked release hashes. Both toolchains reproduced the matrix, semantic diagnostics and shared digests; catalogue validation and all 10 tests passed.

| Preliminary finding | Resolution verified at the pinned revision |
| --- | --- |
| EX-0055 introduced a tile-count input unrelated to the concrete-type lesson. | Use a fixed 2 × 2 mosaic. Square still owns its area and positive-side invariant. |
| EX-0059 needed to separate a role's architectural purpose from a private-field-only refactor. | State that the refactor can also preserve a concrete API; show the desk's role boundary separately from the concrete assembly and fixed semantic oracle. |
| EX-0062 duplicated the account's positive-credit guard and the shared ordinary client passed a concrete value in both versions. | Keep the two independently owned policies: session allowance and account credit validation/capacity. Independently compare the same already-narrowed constructor fixture against both model variants. |
| EX-0063 initially mirrored the full public interface of each state in another role; an intermediate intake receipt exposed data for presentation. | Retain only `ReviewWork`, which excludes a real intake decision about batch membership. Use concrete types when their whole contract is appropriate and construct distinct valid objects on submission, approval, return and revision. |

All cases retain `proposed/candidate`. No additional language decision was needed for these examples. No language specification, compiler/runtime/linter, earlier corpus, skill, or release/canonical gate was changed. The author and collaborator still need to review the PR. A released pinned 0.8 compiler and stdlib, their recorded replay, review of that exact revision, and author approval are still required for canonical classification.

## Author-side corrections and independent re-review (OI-IR-08)

**Reviewed corrected sources:** [fc5f89071c5479b9bdcb4a4542de32d6c47a83ef](https://github.com/Okkama-lang/okkama-idioms/commit/fc5f89071c5479b9bdcb4a4542de32d6c47a83ef). This section supersedes the prior review's conclusion for EX-0058 and EX-0059; the earlier section remains evidence of the earlier revision only. The eight other scenario directories are unchanged.

- **EX-0058:** Removed the redundant `PixelArea` role and its `does` declaration. The concrete `TileImage` is sufficient for its one pixel-area interaction. Legitimate heterogeneous `PhysicalArea` aggregation, the intentionally wrong mixed-unit variant and the nominal-conformance specimen are unchanged. Both stdout oracles are unchanged: the intentionally wrong estimate remains 53/2, while the corrected path reports 41/2 cm² and 6 px² separately. In a temporary copy, trying to put `TileImage` back into `@PhysicalArea` was rejected on both compilers with `Array element must be PhysicalArea, got TileImage`.
- **EX-0059:** Added an actual seat-reservation operation, not an illustrative extra method. The booking flow uses concrete `Quota.reserve` to evolve capacity from six to four to zero and rejects invalid requests at the operation. The preliminary `SeatRequest` can ask only `permits`, not reserve; this is real narrowing, unlike the full-interface `Shape` mirror in EX-0055. One physical `consumer.ok` exercises both stores, using the unchanged constructor and verifying the original and intermediate quotas remain unchanged. The narrow reservation specimen rejects on both implementations with one intended diagnostic. Temporary controls caught excluding the exact fit, removing the reserve capacity guard, or reusing stale state in either successor implementation. Changing the role signature rejected the unchanged consumer. No temporary controls are committed.

Each official macOS arm64 Okkama/Sparrow 0.7.4 and 0.7.5 release with its own bundled standard library passed **21 source checks, 21 builds, 21 bytecode checks, 42 exact outputs across JIT/interpreter, and 13 focused compiler rejections** (11 existing checks plus the same quota specimen run with both implementations). The catalogue validator and all 10 unit tests passed. EX-0059 shared SHA-256 values at the corrected revision:

- `consumer.ok`: `53936447c7b35c5de382d45400e4893a3194d6ad8ccc3d67bf066c0d95410eb8`.
- `contract.ok`: `7c5c369b07885302efea192bf356f7d72cb298a95ba4f068369233baf5d96b73`.

**Reviewer:** OI-IR-08, independent of the two corrections. **Disposition:** no blockers in the two corrected scenarios; retain candidate classification. From a fresh Git archive of the pinned correction commit, the reviewer independently reproduced the full matrix on both verified release kits, the shared file hashes, and the validator and unit-test results. The reviewer also verified that the eight accepted scenario directories remained byte-for-byte unchanged. The original review does not grandfather the two revised designs, and this review does not authorize canonical classification or merge.
