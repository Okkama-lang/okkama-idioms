# OI-029 candidate verification and independent review

**Reviewed implementation:** [`4b6e3b78c7eea1136033362b74a8b8f1df4ecd9f`](https://github.com/Okkama-lang/okkama-idioms/commit/4b6e3b78c7eea1136033362b74a8b8f1df4ecd9f). This verification record is a separate commit.

## Replay

The [manifest](replay.json) lists the source assemblies and fixed stdout oracles. Both runs used checksum-verified [official macOS arm64 archives](README.md#reproduce) and their matching bundled stdlibs. The independent reviewer repeated the full matrix from a fresh archive.

| Okkama / Sparrow / bundled stdlib | Source checks | Builds | Bytecode checks | Exact stdout (JIT / interpreter) |
| --- | ---: | ---: | ---: | ---: |
| 0.7.4 | 9 | 9 | 9 | 9 / 9 |
| 0.7.5 | 9 | 9 | 9 | 9 / 9 |

Repository validation: 7 templates and 112 catalogue records; all 10 validation unit tests passed. No compiler-rejection specimens: the before alternatives are deliberately compilable, and invalid domain inputs are checked as typed failures during replay.

| Shared physical source | SHA-256 |
| --- | --- |
| EX-0086 `consumer.ok` | `69530603238a7cac8c2306497f0d85b4fc76b038788e09966c0429bad6b96b52` |
| EX-0088 `consumer.ok` | `d8346706413e5e6f56d51bf0895e95d86f39477cdd31e6fbe7d66f4fc750b8fc` |

## Independent architectural review

**Reviewer OI-IR-12:** independent OpenAI reviewer, not an implementer. **Disposition:** no blockers.

- **EX-0086:** The product owns the nonnegative-price invariant. The listing caps exist for actual display; the renderer does not determine sales behavior. The same consumer distinguishes free from unpriced only when the model preserves that distinction.
- **EX-0087:** `Presence` is an update input, not stored contact state. The customer owns validation and the interpretation of omit, clear, and supply; the contact card is for display. Both original objects are retained for predecessor checks.
- **EX-0088:** An unavailable directory cannot establish whether a customer exists. The shared application consumer offers registration only on a completed lookup with no match in the corrected variant.
- **EX-0089:** Both consumers retain distinct application decisions and delegate subscription eligibility to its owner. Equal results verify preserved behavior; only source review establishes where the policy lives.
- **EX-0090:** The optional instruction has a stated default; the destination is required. A blank note remains a supplied value. Date alternatives differ by the planner's next action, without pretending that unknown and not applicable are the same.

## Targeted controls

The following disposable edits compiled and passed bytecode checks but disagreed with the corrected fixed oracles in both Sparrow modes on both releases. None was committed:

- EX-0086: collapse the explicit zero price into absence.
- EX-0087: clear the telephone on omission.
- EX-0089: allow access on the first denied day by changing `<` to `<=`.
- EX-0090: replace an explicitly blank instruction with the default; separately, treat a pickup's non-applicable delivery date as unknown.

OI-IR-12 independently reproduced the zero, omission, expiry and blank-note controls and also replaced the unavailable-directory failure with a false miss (EX-0088). The latter incorrectly offered registration, disagreeing with the fixed oracle on both engines and releases.

No Linux or Okkama 0.8 replay, canonical promotion, or author-side acceptance of the corpus is claimed.
