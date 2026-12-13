# Semantic Failure — candidate examples

[OI-036](../../../idioms/OI-036.md) examines when a contract could not be fulfilled, when a result is a legitimate alternative, and which behavioral object owns the distinction. Detect and signal failures early; recover only where the caller can make a meaningful decision. Invariant defects are not ordinary business refusals. This is a candidate corpus, not a universal exception architecture or a canonical promotion.

| Example | Concern |
| --- | --- |
| [EX-0125](expected-alternatives/EX-0125.md) | Expected business alternatives |
| [EX-0126](contract-dependent-failure/EX-0126.md) | Failure representation depends on contract |
| [EX-0127](absence-is-not-failure/EX-0127.md) | Absence is not failure |
| [EX-0128](recoverable-domain-failure/EX-0128.md) | Recoverable domain failure |
| [EX-0129](input-versus-invariant/EX-0129.md) | Invalid input versus broken invariant |
| [EX-0130](error-payloads/EX-0130.md) | Meaningful error payloads |
| [EX-0131](uncertain-effect/EX-0131.md) | Definitive failure versus unknown effect |
| [EX-0132](partial-success/EX-0132.md) | Semantic partial success |
| [EX-0133](misleading-defaults/EX-0133.md) | Misleading defaults |
| [EX-0134](semantic-try-optional/EX-0134.md) | Semantic use of try? |
| [EX-0135](semantic-try-assertion/EX-0135.md) | Semantic use of try! |
| [EX-0136](failure-aware-substitution/EX-0136.md) | Failure-aware role substitution |
| [EX-0137](fail-before-effects/EX-0137.md) | Fail before effects |
| [EX-0138](semantic-origin/EX-0138.md) | Failure at the semantic origin |
| [EX-0139](invariant-containment/EX-0139.md) | Invariant containment |

## Replay

Using the [pinned compiler, Sparrow and matching stdlib](REVIEW.md):

```sh
python3 tools/check-semantic-failure.py --okkama /path/to/okkama --sparrow /path/to/sparrow --stdlib /path/to/std
python3 tools/validate.py
python3 -m unittest discover -s validation -v
```

Use repeatable `--case ID` to select cases. Positive and intentionally wrong compilable implementations use exact independent stdout expectations. A bad implementation must give the specifically predicted wrong observation, not merely any mismatch. Panic fixtures run separately from recoverable cases and require the exact exit status, pre-termination stdout, and an entry-point-specific diagnostic (source location or Sparrow symbol). The runner checks explicitly named absent files when a prohibited effect is observable in the filesystem. Compiler rejection, if specified, is a separate kind of evidence.
