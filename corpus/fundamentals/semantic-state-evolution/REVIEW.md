# OI-014 candidate verification and independent review

**Reviewed implementation:** [9953371f302adeef4317c5ccfd3d883c2d5f021a](https://github.com/Okkama-lang/okkama-idioms/commit/9953371f302adeef4317c5ccfd3d883c2d5f021a). This document is recorded separately from that source revision.

## Replay results

The [manifest](replay.json) lists the exact functional assemblies, fixed stdout oracles, and isolated compiler diagnostic. Each run used official macOS arm64 Okkama and Sparrow from the same release archive with its matching bundled standard library explicitly selected. The archive SHA-256 values and commands are in [the corpus index](README.md#reproduce). The host was macOS 27.2.1 arm64; ICU was not found and was not needed by these examples.

| Release | Source checks | Builds | SPB checks | Exact stdout (JIT / interpreter) | Semantic rejections |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0.7.4 | 16 | 16 | 16 | 16 / 16 | 1 |
| 0.7.5 | 16 | 16 | 16 | 16 / 16 | 1 |

EX-0069's isolated bare call is rejected at line 5 with `Successor action result must be used`. The ordinary checkout that consumes a result and then wrongly continues from its predecessor is a positive build with an intentionally incorrect domain outcome, not a compiler rejection. Repository validation checked 7 templates and 87 catalogue records; all 10 validation unit tests passed. GitHub validation is separate from the local compiler replay.

### Shared physical sources

| Scenario | Source | SHA-256 |
| --- | --- | --- |
| EX-0067 | `consumer.ok` for both invoice implementations | `a26292396344d18cfe67c4eb5199f3d2c11e546cab16afd43f91216cb90d846c` |
| EX-0068 | `ledger.ok` for all client interactions | `e41e27f02aa684dfd0ff64abad054ce2b60cf033a4192a9d6d39de73ab8228cf` |
| EX-0068 | `connector.ok` for ordinary effects and real configuration evolution | `e62cc4408baab2bbb7bf85bbae4e6b334eaffc45e5f79a82baf73f6d96bb220d` |
| EX-0069 | `cart.ok` for all consumers and the diagnostic specimen | `3556104c7486147a2b4d555d0f98ff2dfd74ae17e4badab80181391862b897df` |

### What was checked beyond the corpus output

- Preparation probes on both releases distinguish staging from assignment and construction. An empty successor and a successor with an unrelated tail expression can preserve the predecessor's state; the tail expression is not the result. A temporary intentionally defective successor that stages a negative count passes through even when construction forbids negative counts: the constructor check is not automatically rerun.
- The parser rejected `with` and `with_*` action names in the probes, while `withcount` and `withCount` compiled. This does not make a differently spelled setter idiomatic. Both released compilers rejected rebinding a local `int`; positive EX-0070 rebinds a successor-capable local inside a loop.
- Legitimate cap results are used for billing, scheduling, tracking and sales representations in the new corpus. The existing, unchanged OI-013 EX-0061/0062 were replayed separately on both kits to check composition and role-typed successor semantics rather than duplicate them here.
- Seventeen temporary compiling controls were tested on both toolchains in both Sparrow modes, and all disagreed with the fixed oracles in the intended way. They cover equal cutoff and blank printable recipient (0064); invalid delivery (0065); empty interval and an unstaged end (0066); missing settlement, overpayment and copying the new reading over the predecessor history (0067); skipped ledger append and discarded new configuration (0068); stale continuation (0069); wrong branching baseline and lost iteration (0070); and registration before a closed-intake error, no registration before lost confirmation, lost accepted successor state and a missing re-registration guard (0071). No faulty temporary control was committed.

Neither Linux nor Okkama 0.8 compiler replay was performed. The simulated ledger/registry establishes observed effect ordering only, not concurrency, durability, rollback, or safe retries. No new normative text, benchmarks, or canonical gates are introduced. The candidates still require pinned 0.8 replay, independent review of the applicable revision, and author-side acceptance before canonical classification.

## Independent architectural review

**Reviewer OI-IR-09:** independent OpenAI architecture reviewer, not an implementer. **Disposition:** no blocking findings for the eight candidate scenarios. The reviewer extracted the exact source commit into a fresh directory and independently reproduced both release matrices, the shared hashes, the semantic diagnostic, the catalogue validator, and the ten validation tests. Five supplemental compiling mutants (interval guard, settlement check, stale cart, wrong travel baseline, and lost-confirmation ordering) also independently disagreed with their fixed oracles in both modes on both releases.

- **EX-0064:** The initial printable sheet only concatenated strings already formatted by the quotation. The revised sheet takes document facts, owns the layout, and checks its own admissible inputs. The exclusive cutoff is explicit; a directly constructed sheet with an empty recipient is rejected. Extending the offer, constructing another offer, and preparing a printable sheet remain distinct contracts.
- **EX-0065/0066:** Both contrasts are substantive: the setter accepts an invalid lifecycle transition, whereas each separate booking mutation preserves a valid interval but shifts coordination to the wrong boundary.
- **EX-0067/0069/0070:** The old invoice's read has a demonstrable wrong result; reading the old measurement is intentional. The stale cart's first successor is actually consumed, yet checkout starts from the wrong value. The travel alternatives are independently meaningful, and retained alternatives are checked after sequential rebinding.
- **EX-0068/0071:** Changing ledger state need not produce any new connector state. In the shipment fixture, the registry really records acceptance before losing confirmation; membership is later observed independently and the predecessor never gains dispatch authority. The revised scenario also proves that an already registered shipment rejects before an otherwise available spare registry records it. This is not a global idempotency rule.

The independent disposition covers the pinned implementation only. It neither merges the PR nor authorizes canonical classification.
