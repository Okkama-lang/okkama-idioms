# Semantic Equality — candidate examples

[OI-033](../../../idioms/OI-033.md) separates language-defined structural equality from canonical comparison, domain identity, resource identity, ordering, and independently meaningful equivalence. An intentional domain question can use behavior instead of redefining `==`. These candidates do not change the language or the stable/canonical gates.

| Example | Concern |
| --- | --- |
| [EX-0152](common-comparable-type/EX-0152.md) | Equality within a common comparable type |
| [EX-0153](composite-values/EX-0153.md) | Composite structural equality |
| [EX-0154](canonical-representation/EX-0154.md) | Canonical representation |
| [EX-0155](preserved-representation/EX-0155.md) | Preserve meaningful original representation |
| [EX-0156](common-valuation/EX-0156.md) | Explicit common valuation |
| [EX-0157](successor-identity/EX-0157.md) | Identity across successors |
| [EX-0158](identity-versus-conditions/EX-0158.md) | Identity versus condition equivalence |
| [EX-0159](offer-equivalence/EX-0159.md) | Different meaningful equivalences |
| [EX-0160](role-results/EX-0160.md) | Comparing results of roles |
| [EX-0161](noncomparable-collaborators/EX-0161.md) | Noncomparable collaborators |
| [EX-0162](alternative-tags/EX-0162.md) | ADT tags and payloads |
| [EX-0163](resource-observations/EX-0163.md) | Resource identity and observations |
| [EX-0164](collection-membership/EX-0164.md) | Value versus identity membership |
| [EX-0165](ordering-not-equality/EX-0165.md) | Ordering is not equality |

## Replay

Using the [pinned compiler, Sparrow and matching stdlib](REVIEW.md):

```sh
python3 tools/check-semantic-equality.py --okkama /path/to/okkama --sparrow /path/to/sparrow --stdlib /path/to/std
python3 tools/validate.py
python3 -m unittest discover -s validation -v
```

Repeat `--case ID` to select scenarios. The runner executes both source and bytecode with JIT and interpreter and compares exact independent expectations. An intentional compiling counterexample must differ from the shared positive oracle and match its independently specified wrong outcome. The compiler-only fixtures require exit 1 and the complete diagnostic with only the scenario path prefix removed.
