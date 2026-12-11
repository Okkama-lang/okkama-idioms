# Verification and independent review

## Functional evidence

The checked-in replay uses macOS arm64 Okkama and Sparrow 0.7.4 and 0.7.5 with their matching bundled standard libraries. The [archive checksums and commands](README.md#reproduce) identify the reproduction inputs. No external service, timing, profile, or memory measurements are involved.

| Per release | Observed |
|---|---:|
| Candidate variants: source check, build, bytecode verify | 21 each |
| Exact expected stdout, across Sparrow JIT and interpreter | 42 |
| Separate legal cap grammar/control program | 1 built; 2 exact executions |
| Focused compiler rejection specimens | 3 |

The rejected profile member and use of `self` are semantic diagnostics. The cap field with a parameter is rejected by the cap grammar, not by a purity analysis. EX-0048's effectful path is a *functional*, compilable counterexample to treating `self` and parameter restrictions as purity guarantees.

| Scenario | Shared physical file | SHA-256 |
|---|---|---|
| EX-0047 | `consumer.ok` | `ae46f19ffe1d483678b462081277690342dedfb6e77617485184e6e899794f57` |
| EX-0050 | `consumer.ok` | `3a8e70241a1c3c546340c4d48cfd0f1b6fa3d3e0b1fedd2c9f3960414d4b4d6d` |
| EX-0051 | `consumer.ok` | `e4bf495a06a70212b4025fc13aa2780e986031b8f3396e18604fdaccbf09cc60` |
| EX-0052 | `consumer.ok` | `a71d1c47182e6461104ed7eef9d01d7b8d4ccf053367072a48faca868e2c24cd` |

EX-0047 shows the same consumer across storage alternatives. EX-0050 uses one report and driver, EX-0051 uses one driver at the policy boundary, and EX-0052 uses one report and driver against the original report field set. Business consumers change where responsibility moves. In particular, the equal baseline oracles for EX-0050–0052 are evidence about the tested outputs, not proof of architectural equivalence. EX-0048 and EX-0049 have intentionally different oracles, for acquisition/failure timing and divergent invoice totals respectively.

## Targeted controls

Temporary changes were made in disposable copies, not committed. Both release kits and both engines detected all sixteen behavioral changes: stale avatar, swapped billing detail, missing name separator, invalid badge acceptance, wrong complimentary fee; unintended feed reacquisition, a rebate threshold excluding equality, totals mixing currencies; inclusive payment threshold, omitted denomination guard, wrong signed ledger interpretation, inclusive subscription end, empty-period acceptance, dropped stock quantity guard independently in Before and After, and rejection of an exact stock fit. Three additional temporary source controls on both releases caught renaming a published fee member and confirmed the deliberate removal of a period cap and a stock hold member. These are checks of specific regression probes, not a measurement of complete coverage.

## Limits

No Linux, Okkama 0.8, canonical classification, or production compatibility claim. Checks establish these fixtures' outputs and compiler diagnostics, not the correctness of every cap or a universal guarantee of purity.
