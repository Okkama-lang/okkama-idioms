# OI-028: Semantic Alternatives, candidate examples

[OI-028](../../../idioms/OI-028.md) distinguishes a closed set of meaningful data alternatives from behavior owned by an object and alternative implementations selected through a role. The deciding question is who owns the interpretation, not how many `match` expressions appear.

| ID | Scenario | Decision to look for |
| --- | --- | --- |
| EX-0072 | [Typed module contracts](typed-module-contracts/EX-0072.md) | Translate wire strings at the boundary; share the same mode type inside. |
| EX-0073 | [Structural validity](structural-validity/EX-0073.md) | Use variants to rule out incompatible fields without confusing shape with payload validation. |
| EX-0074 | [Validated payloads](validated-payloads/EX-0074.md) | Give discount behavior and invariants to the payload objects; retain the offer description as data. |
| EX-0075 | [Behavioral ownership](behavioral-ownership/EX-0075.md) | Keep lifecycle state internal when its interpretation is the subscription's job. |
| EX-0076 | [Interaction outcomes](interaction-outcomes/EX-0076.md) | A closed payment outcome may be matched independently by clients that own their own next steps. |
| EX-0077 | [Independent interpretations](independent-interpretations/EX-0077.md) | Evaluate, format, and simplify the same AST without replacing its nodes with behavioral objects. |
| EX-0078 | [Alternatives versus polymorphism](alternatives-versus-polymorphism/EX-0078.md) | Keep the preference as an enum; select a delivery implementation before invoking the shared consumer. |
| EX-0079 | [Semantic precision](semantic-precision/EX-0079.md) | Keep a useful Boolean query and give reasons to the client that needs them. |

## Read the examples in pairs

- **EX-0073 / EX-0074:** A variant controls which payload exists; an intrinsic payload invariant still needs a valid construction boundary.
- **EX-0075 / EX-0076:** Repeating a subscription's access rule is not the same as interpreting a payment outcome for independent next steps.
- **EX-0077 / EX-0078:** Several interpretations of one data structure are legitimate. Several implementations of one behavioral contract call for a different abstraction.
- **EX-0072 / EX-0079:** A closed set of named modes earns a type; a genuinely binary answer need not be renamed with a two-case enum.

Primitive payloads, Boolean results, data structures and external matching are not anti-patterns by themselves. Intentionally incorrect functional alternatives are compiled and compared with observed outputs; scenario notes separately state the intended domain results. Compiler-rejection specimens are not executable alternatives. No new language, error-handling, equality or `Maybe` rules are defined here.

## Reproduce

Use the official macOS arm64 archive from [0.7.4](https://github.com/Okkama-lang/okkama/releases/tag/v0.7.4) or [0.7.5](https://github.com/Okkama-lang/okkama/releases/tag/v0.7.5). Set `KIT` to its extracted directory and use the bundled stdlib for that exact release.

- 0.7.4 archive SHA-256: `95fad5cdcf105c56abc21c24b19e2ee6398d95af44690a179bf06b33afa69324`
- 0.7.5 archive SHA-256: `3d1174ed2f3d3c75942ce7cfc441de65d172fa3f64b1609f94dfc2007f5bbc5e`

```sh
python3 tools/check-semantic-alternatives.py \
  --okkama "$KIT/bin/okkama" --sparrow "$KIT/bin/sparrow" \
  --stdlib "$KIT/lib/okkama/std"
python3 tools/validate.py
python3 -m unittest discover -s validation -v
```

The [manifest](replay.json) records the exact source assemblies, fixed stdout oracles and diagnostic anchors. Use `--case EX-0072` (repeatable) for a focused replay. The runner checks sources and emitted bytecode, compares exact output in both Sparrow modes, fingerprints physically shared sources and checks focused compiler rejections. It does not collect timings.

All eight examples remain proposed candidates. Canonical classification still needs a pinned released 0.8 compiler and stdlib, replay, independent review of the exact revision, and author acceptance. See [verification and independent review](REVIEW.md).
