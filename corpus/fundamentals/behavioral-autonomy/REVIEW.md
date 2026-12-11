# Independent review: Behavioral Autonomy candidates

**Reviewer:** OI-IR-01 (independent AI reviewer; no implementation role).

**Reviewed source and scenario revision:** [2730568f10c2cb4788bdf693315567925e09eaa1](https://github.com/Okkama-lang/okkama-idioms/commit/2730568f10c2cb4788bdf693315567925e09eaa1).

**Outcome:** no blockers to candidate publication. This public record is transcribed by the maintainer, not a human sign-off or author approval.

## Evidence

The reviewer inspected all eight scenarios and independently replayed the exact assembled revision using the extracted Okkama 0.7.4 macOS arm64 release and its stdlib. All 17 compiler checks and all 34 runtime comparisons in JIT and interpreter mode matched their fixed oracles. The reviewer also challenged the exact-balance condition, the order of projected names, the sign of a bundled premium credit, and equality at the alert threshold. The four temporary changes were detected and were not retained.

## Findings and resolution

- **EX-0008:** Geometry is inside the rectangle; the workshop wrapper is only a comparison seam. The scenario now states that a single consumer could call `area()` directly.
- **EX-0009:** Withdrawal limits belong to the guarded successor. The committed oracle drives the cash-desk path. Separately, the maintainer tested a temporary direct call on an account with 10 units: `withdraw(11)` returned the insufficient-funds error and the original balance was still 10 in both engines. The probe is supplemental, not part of the 34 corpus executions.
- **EX-0010/0011:** A stored choice can answer a semantic question directly; a directory cap intentionally exposes the fields the exporter needs. Contact permission stays behavioral.
- **EX-0012/0013:** The unchanged physical consumer in EX-0012 compiles against the same typed cap and role in both representations. EX-0013 keeps document rendering valid through an unchanged cap and confines the misplaced total calculation to the original collection path.
- **EX-0014:** Behind unchanged caller and premium behavior, delegated rules can evolve separately. If all rules evolve together, the direct version remains a reasonable autonomous design.
- **EX-0015:** The three designs replay below, at and above the threshold. The same payment can lead to different decisions under two operations-owned profiles without teaching the payment why an alert is needed.

## Limits and open questions

Outputs establish agreement on the fixtures, not universal equivalence, ABI compatibility, or proof of idiomatic quality. The suite has not been replayed on the canonical 0.8 toolchain. An author question for a future case: when the threshold comes from a shared monetary or settlement contract rather than an operations preference, which object owns the rule? A second question: which externally promised invoice values should remain in its cap when pricing behavior evolves? Neither has been resolved or made normative in this PR.


## Follow-up following the author's semantic review

The independent review above remains tied to its original SHA. The follow-up clarifies EX-0010's saved preference contract and replays only its two changed variants. The EX-0008 and EX-0009 updates are explanatory; a separate direct-call probe demonstrates the different EX-0009 outcomes without changing the receipt oracle. The original independent review does not cover these changes.
