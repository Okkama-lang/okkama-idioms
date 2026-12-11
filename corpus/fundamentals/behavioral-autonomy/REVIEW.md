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

The independent review above remains tied to its original SHA. At `62efb90`, the maintainer clarified the earlier EX-0010 settings-display example and added explanatory notes to EX-0008 and EX-0009; the separate direct-call probe did not change the receipt oracle. The current EX-0010 revision 2 replaces the display use with a coordinator's decision based on customer permission. The maintainer rechecked and rebuilt both changed variants, verified their bytecode and matched the six expected rows in both JIT and interpreter. Separately, changing the exact-cutoff comparison to strict greater-than trips the current oracle on both boundary rows. Other scenarios were not replayed for this change. None of these follow-ups is covered by the original independent review.
