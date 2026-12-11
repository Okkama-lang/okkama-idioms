# Independent architectural review: OI-004

- **Reviewer:** OI-IR-04, a separate AI reviewer who did not write or edit the examples.
- **Scope:** all nine candidates, their fixed oracles and the replay at [`ff0622b787874f14062992ba53a8d11b57170258`](https://github.com/Okkama-lang/okkama-idioms/commit/ff0622b787874f14062992ba53a8d11b57170258). This later record does not extend the review to a different source revision.
- **Verdict:** no architectural blockers for candidate review. The author and theoretical collaborator retain final review. No previous corpus or accepted idiom was changed; the corpus index links to the new group.

## Findings

| Scenario | Independent finding |
|---|---|
| EX-0026 | Origin plus dimensions becomes exclusive corner bounds (not a field rename). The one physical consumer establishes unchanged named calls, not unchanged support for positional calls. |
| EX-0027 | The before path rejects conflicting redundant data; the after path owns the offset derivation. Valid membership and deliberate differences have independent expectations. |
| EX-0028 | A public exclusive cutoff forces conversion in the coupled client; both intentional shorthand and the full constructor retain the named budget contract. |
| EX-0029 | Both long invocations compile and match; the named-argument preference is distinct from a genuinely named-only shorthand signature. |
| EX-0030 | One consumer observes both the explicit sentinel acceptance and the changed omitted-size behavior; neither is misrepresented as equivalence. |
| EX-0031 | The standard-library `Instant` and `Duration` types justify the alternative inputs. Both paths enforce the interval invariant and share the same boundary behavior. |
| EX-0032 | Request behavior and its trace/summary caps justify the cohesive inputs. The defect is the unrelated billing dependency, not 15 named arguments. An imprecise trace description was clarified before the reviewed revision. |
| EX-0033 | Exact traces cover delegation and show no mock transport calls during construction. An additional relay changes a deliberate outcome without changing the composed client source. |
| EX-0034 | A start plus term becomes a stored period. The same physical client uses the same named constructor, access role, and both typed caps. Equal summary fields do not imply equal behavior or billing; nothing is reconstructed from a cap. |

No unresolved language-semantic questions blocked the fixtures. The index and individual documents describe the intended contracts and the limits of each comparison.

## Replays and shared sources

The independent reviewer replayed a Git archive of that exact revision with freshly extracted, checksum-verified Okkama/Sparrow **0.7.4** and **0.7.5** macOS arm64 archives (matching bundled stdlib, no ICU). The implementers also replayed the entire revision. Per release: 21 source checks, 21 builds, 21 bytecode verifications and 42 exact stdout comparisons (21 variants in both Sparrow engines). Seven templates and 42 records validated; all ten validation unit tests passed. No Linux or 0.8 replay was run.

| Shared artifact | SHA-256 in both builds |
|---|---|
| EX-0026 `consumer.ok` | `3b29237227130cb5f6ce327fe1eb757761e21e77a214d0ef1676ece5d493bef6` |
| EX-0034 `consumer.ok` | `910b780bd0aedb9a77dae6145b790cc1487c5878cfc1631b3e2a52e0a98f136a` |
| EX-0033 `composed.ok` | `4c17d611b0083064d0adf695d9bee4be2755cda21197498a34a41606f39a076a` |

Each shared artifact was passed directly to the compiler from its single repository path. The checker verifies it has not changed between variants. Fixed, independently specified oracles are checked even when two variants use the same source.

## Temporary controls

The implementers checked representative incorrect alternatives in temporary copies. The reviewer did not independently repeat these controls. Compiler rejections are distinct from stdout mismatches; the latter built and verified but failed the fixed oracles in both engines.

| Case | Rejected by source check | Detected by fixed stdout |
|---|---|---|
| EX-0026 | Rename public width parameter | Expand the exclusive right corner |
| EX-0027 | — | Admit a conflicting caller-supplied offset |
| EX-0028 | Pair the original named client with the coupled cutoff constructor | — |
| EX-0029 | Call named-only shorthand positionally | Swap first-delay and per-retry increase |
| EX-0030 | — | Change the documented default from 25 to 26 |
| EX-0031 | — | Drop the invariant guard from the duration overload |
| EX-0032 | — | Treat the deadline as inclusive |
| EX-0033 | — | Ignore the supplied retry policy |
| EX-0034 | Rename a constructor parameter or a billing-cap member | Treat the period end as inclusive; admit a zero term |

EX-0026–31 controls were run on both releases; EX-0032–34 controls were run on 0.7.5. No temporary variants are in the corpus. This work is not evidence for any unrelated compiler guarantee, real network behavior, or canonical status. Candidates still require the pinned 0.8 replay, review on that revision and owner acceptance.
