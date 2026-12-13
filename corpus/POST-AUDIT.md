# Foundational corpus: post-audit verification

The catalogue remains at 18 idioms and 175 candidate examples. This is a correction pass on existing contracts, not a new idiom, a canonical promotion, or a prescribed architecture for applications. Existing expected output rows are preserved. New rows and tests cover previously unprotected paths.

## Corrections

| Scope | Candidate changes |
|---|---|
| Behavior and representation | EX-0009 keeps account validity with the account and removes a pass-through desk from the corrected design; EX-0011 and EX-0043 expose report data through caps; EX-0070 establishes tariff and price before projection; EX-0127 separates the storage key from the customer copy; EX-0141 forms the commercial total from domain operations rather than an invoice projection. |
| Behavioral contracts | EX-0051 removes a role with no independent purpose; EX-0052, EX-0056, EX-0057, and EX-0075 use direct calls or give the consumer an independent responsibility. Roles that narrow actual capabilities or preserve a needed independent contract remain, including single-implementation roles. |
| Confirmation and effects | EX-0112 cannot complete a pending purchase without observing the registered supplier submission; EX-0113 does not construct paid requests from caller-supplied flags and rejects conflicting reservation quantities; EX-0123 retains the first registered publisher and scopes the journal to its outlet, key, and edition. |
| Invariants and diagnostics | EX-0098 carries its original filesystem failure; EX-0106 rejects a wrong-key save before effects; EX-0108 retains the original SQLite refusal after a statement itself rolls back; EX-0109 keeps simulated acknowledgement loss separate from route selection; EX-0110 and EX-0111 reject invalid source figures; EX-0156 distinguishes invalid amounts from unavailable rates; EX-0169 checks the hidden allocation's invariant indirectly; EX-0174 rejects an empty destination without freezing the desk’s routing policy into the register. |
| Scope and catalogue | EX-0146 is explicitly a dual-failure specimen, not a normal publication/cleanup workflow. EX-0171 identifies an absolute departure cutoff. EX-0164 links the preserved OI-048 disposition. OI-065 refers to OI-060 for the removal criterion; OI-033 clarifies explicit ADT tag tests without changing equality. DEC-0017 and DEC-0018 record the author's acceptance of OI-033 and OI-061 separately from example classification. |

One fixed feed in EX-0148 remains an explicit assumption. The examples do not prescribe application-wide authorization, rehydration, resource provenance, concurrent successor persistence, or distributed consistency. EX-0123 does not independently authenticate a supplied receipt; its workflow supplies one from the publisher registered for that publication. EX-0174 permits any nonempty assigned route instead of treating the desk's current two outputs as a register-level closed vocabulary. OI-061's normative text and the OI-048 disposition are unchanged.

## Replay of the corrected sources

Source revision: [`d58343505560ef44a0f2c74ac0a6b7abb09a0c82`](https://github.com/Okkama-lang/okkama-idioms/commit/d58343505560ef44a0f2c74ac0a6b7abb09a0c82), replayed from a clean Git archive on macOS arm64. Use each group's existing README command.

- **Okkama/Sparrow 0.7.4 and 0.7.5, matching archive stdlib:** eleven groups, 343 source/build/bytecode checks each, 686 exact-output executions across Sparrow JIT and interpreter, 44 intended compiler/semantic rejections, and two legal controls. EX-0001–0015 use the original 0.7.4 baseline; the other groups in this release matrix used both.
- **Pinned Okkama/Sparrow 0.9.0-dev**, core [`4d7d3201188505ccb114b58855b3ba0c000720f9`](https://github.com/Okkama-lang/okkama/commit/4d7d3201188505ccb114b58855b3ba0c000720f9), matching stdlib tree `c13fa7caaf18d862759b1a5b5f8ed8b664d03540`: seven groups. Ordinary programs replayed from source and verified bytecode in JIT and interpreter; native tests used their separate test entry points.

| Development-toolchain group | Result |
|---|---|
| Semantic Fakes | 13 assemblies; 48 positive executions, 4 intended behavioral negatives |
| Semantic Collaboration | 18 assemblies; 92 exact process outputs across 72 replays; 3 compiler rejections |
| Semantic Effect Boundaries | 11 assemblies; 36 exact-output passes, 8 behavioral rejections, 1 compiler rejection |
| Semantic Failure | 28 assemblies; 72 exact-output passes, 24 behavioral rejections, 16 fatal executions, 1 compiler rejection |
| Failure Boundaries | 25 assemblies; 48 exact-output passes, 4 behavioral and 4 diagnostic counterexamples, 12 diagnostic exits, 20 deliberate terminal exits, 12 fatal executions |
| Semantic Equality | 17 assemblies; 56 exact-output passes, 12 behavioral rejections, 9 compiler rejections |
| Behavioral Testing | 16 positive and 15 intended-negative suites; 124 runs, 420 named outcomes; production/test entry-point control passed |

Catalogue validation: 7 templates and 211 records; all 10 validation tests passed. The existing pinned 0.8 canonical gate was not changed or asserted to pass. No new platform compatibility is claimed.

## Independent review

- **OI-IR-25, `review_foundations`**, on [`2ccfa0bfbdd8a6394b3ca9bdaff09ab13d053efa`](https://github.com/Okkama-lang/okkama-idioms/commit/2ccfa0bfbdd8a6394b3ca9bdaff09ab13d053efa): catalogue and EX-0009, 0011, 0043, 0051, 0052, 0056, 0057, 0070, 0075. No blockers. Ran six affected runners, 199 assemblies, 398 exact outputs, 44 intended rejections and two legal controls. Both engines caught a scratch overdraft regression. Checked explicit ADT comparison against the pinned language decision. Later source commits did not change this review scope.
- **OI-IR-26, `review_local`**, on the same exact revision: EX-0098, 0106, 0108–0111, 0127, 0141, 0156, 0164, 0169, 0171, 0174. No blockers. Replayed 13 ordinary assemblies and ten native suites, 48 positive and four intended behavioral counterexample runs, two compiler rejections and 136 named native outcomes. Scratch regressions independently showed that a wrong-key save consumes a later valid save's fault and that redundant SQLite rollback conceals the original top-level refusal. Both were detected in all four entry-point/engine combinations. Later source commits did not change these scenarios.
- **OI-IR-27, `review_effects`**, on the corrected source revision `d58343505560ef44a0f2c74ac0a6b7abb09a0c82`: EX-0112, 0113, 0123, 0146. No blockers. Four source/build/bytecode checks, 32 exact process executions and four cleanup diagnostic exits, covering source and bytecode in both engines. The compiler rejected supplying a paid constructor flag and calling settlement directly. Removing supplier observation or allowing the publisher binding to be overwritten produced the wrong results in all four scratch replay routes.

The review identifiers above name independent reviewers, not a GitHub approval from the author. The author still reviews the consolidated PR before merge.

## Author-review follow-up: EX-0098

The common `PickupNotes` failure `NotesError.unavailable` has no storage-specific payload. The filesystem adapter translates inside the relevant catch so the runtime retains the actual `FileError` as the immediate cause in diagnostic reports ([pinned language reference](https://github.com/Okkama-lang/okkama/blob/4d7d3201188505ccb114b58855b3ba0c000720f9/docs/agents/language.md#L1323-L1336)). Confirmed absence remains a successful lookup; an unavailable store is a typed failure. The shared consumer, fake/real entry points and existing stdout oracles are unchanged.

**OI-IR-28, `review_local`**, independent of this correction's implementer, reviewed the exact [`086eabfc4fca66230f9fb06c7f4240099abee3a1`](https://github.com/Okkama-lang/okkama-idioms/commit/086eabfc4fca66230f9fb06c7f4240099abee3a1) archive. No blockers. The complete Semantic Fakes matrix on the same pinned 0.9.0-dev kit passed 14 source checks, builds and bytecode checks each, 48 positive executions, 4 expected behavioral negatives, and 4 causal diagnostics (source and bytecode, JIT and interpreter). The diagnostic oracle requires exit 1, empty stdout, `NotesError.unavailable`, and the immediate `FileError.not_found("missing-notes/12.txt")` cause. A compiling review control translated the error after leaving its catch. It passed the old reopen oracle and retained the public error, but omitted the cause in all four modes; the new oracle rejected it. Catalogue validation and all ten validation tests were repeated. Other examples, normative text, and approval decisions did not change in this follow-up.
