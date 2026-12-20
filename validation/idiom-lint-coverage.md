# Okkama idiom diagnostic coverage

Baseline: Okkama develop `d5a96bc740f12b845025eb69da9998bfd0997fd7` and accepted catalogue `371c23b473267610573b00c5abd768c2a2a97b32`. The table covers all 18 accepted foundational idioms; recurring concerns are split where the enforcement boundary differs. The catalogue contains 175 foundational examples plus eight separate OI-066 candidates at this baseline. "Review" means no automated judgment is claimed. Language guarantees are compiler checks, not new lint rules. Heuristics are Note only until evidence and separate approval justify otherwise.

| Idiom and proposition | Layer / baseline implementation and test | Fact and analysis input | Witness / exception / false-positive risk | Gap or review question |
| --- | --- | --- | --- | --- |
| [OI-001](../idioms/OI-001.md) action semantics | review | Typed declarations distinguish action families; no reliable semantic inference | Same render promise vs unrelated execute; protocol executor is legitimate | What does every admitted key promise? |
| [OI-002](../idioms/OI-002.md) direct field exposure | lint Note; [accessor implementation][lint] and [positive, negative and span tests][accessor-tests] | Public zero-parameter action body is a field read; THIR | Exposed private field vs meaningful semantic boolean; semantic intent can be misclassified | Audit keyed spelling [#1634]; parity and documentation [#1633]. Explain the fact, not presumed design. |
| [OI-002](../idioms/OI-002.md) state interpretation | review | State ownership cannot be inferred from names or complexity | Workspace multiplying widths vs asking area; independent interpretation may be intentional | Which object owns the rule? |
| [OI-003](../idioms/OI-003.md) valid construction | compiler + review; [missing initialization and legal control][init] | Definite initialization; syntax/type analysis | Missing initialized field vs meaningful validated external measurement | Which domain-invalid values remain constructible? |
| [OI-004](../idioms/OI-004.md) semantic construction | review | Constructor declaration cannot establish domain meaning | Rectangle corners vs ambiguous raw coordinates; both may be legitimate | Do arguments express a useful stable contract? |
| [OI-007](../idioms/OI-007.md) deferred computations | compiler + review; [once-let conformance][once] | Compiler checks legal bindings; typed syntax does not establish desirable caching | Repeated pure expensive work vs one inexpensive call | What is deferred, and why? |
| [OI-009](../idioms/OI-009.md) representation boundaries | compiler + review; [cap method rejection and legal control][caps] | Cap typing; domain decisions are not inferable | Mapping formatted output vs recomputing financial policy; arithmetic itself is not a violation | Does the cap project an existing result? |
| [OI-013](../idioms/OI-013.md) role narrowing | compiler + review; [nominal conformance and narrowing][roles] | Nominal conformance and resolved role member sets | Render-only reference vs decorative Shape; one implementation is not itself evidence | What relevant capability does the role hide? |
| [OI-014](../idioms/OI-014.md) successor semantics | compiler + review; [snapshot after successor fixture][successor] | Type and successor updates; THIR cannot infer all domain invariants | Valid evolution vs incorrect state transition; recreation of another object may be intended | Is prior state preserved and next state valid? |
| [OI-028](../idioms/OI-028.md) data alternatives | compiler + lint; [ordinary enum lint test][enum] and compiler checks for payload enums | Exhaustiveness over enum alternatives; payload cases checked by analyzer | Missing enum case vs intentional explicit fallback | Preserve existing compiler/lint split; do not repeat analyser errors [#1633] |
| [OI-001](../idioms/OI-001.md) static key validity (development) | compiler, scoped to [#1629]; not in the pinned stable interface | Static key identity/type, same result type and selected signature; resolved declarations | Unknown key or wrong argument must fail even when another variant would fit; valid named argument order is not a lint finding | Do not reimplement validity in lint [#1633] |
| [OI-028](../idioms/OI-028.md) static vs runtime choice | review | Possible structural signal after typed case analysis; intent unknown | Reconstructing a static key vs legitimate runtime parse/allow-list | Who owns interpretation? Research only |
| [OI-029](../idioms/OI-029.md) semantic absence | review | A union or sentinel does not establish contractual meaning | Missing record vs storage failure; legitimate numeric zero | Could a failed observation masquerade as absence? |
| [OI-033](../idioms/OI-033.md) equality and identity | compiler + review; [equality boundary conformance][equality] | Operand/type comparability and ADT tag checks; identity scope is domain knowledge | Equal snapshot vs distinct resource with equal stock | Which logical resource scope establishes identity? |
| [OI-036](../idioms/OI-036.md) semantic failure | compiler + review; [typed throw and catch][throw-catch], [non-error throw rejection][throw-reject] | Fail capabilities and typed propagation; origin of trust not statically known in general | Program-owned encoded fixture vs external config | Is this a recoverable failure or violated assumption? |
| [OI-038](../idioms/OI-038.md) failure boundaries | lint Warning + review; [hidden-error implementation][lint] and [diagnostic test][hidden] | Public action raises hidden error enum; THIR/registry | Externally uncatchable hidden type vs internal failure handled before boundary | What information survives translation? |
| [OI-055](../idioms/OI-055.md) effect boundaries | review | Task/effect markers do not establish external atomicity | Retry with durable idempotency vs duplicated effect | What is observed after uncertain completion? |
| [OI-060](../idioms/OI-060.md) redundant layers | lint candidate + review | One call, unchanged arguments, multiple targets; THIR/registry | Pure routing family vs protocol adapter or generated contract boundary | Is removing the layer observably costly? Sample false positives before escalation [#1635], [#1636] |
| [OI-060](../idioms/OI-060.md) generated module access | convention until explicit compiler contract | Resolved module identity plus explicit generator visibility manifest | Alias bypass vs legal imports within a generated set | Investigate explicit visibility [#1637]; no special knowledge of Template2 |
| [OI-061](../idioms/OI-061.md) testing conventions | convention + review; no automated claim | Keep expected results independent and verify through the public contract; a syntactic test does not establish this | Public output oracle vs assertions about generated names; an external effect may require a semantic fake | Do not prescribe production test hooks or treat coverage as proof |
| [OI-061](../idioms/OI-061.md) behavioral testing | review | Test presence cannot prove a meaningful independent oracle | Two equal-shaped templates swapped; coverage does not detect wrong page | Would a behavioral mutation fail? |
| [OI-064](../idioms/OI-064.md) semantic fakes | compiler + review; [typed-state][fakes] and [missing-member][fake-missing] fake fixtures | Role signature and fake syntax; substitutability remains semantic | Fake preserves absence vs conflates storage failure | Which independently specified contract does each backend satisfy? |
| [OI-065](../idioms/OI-065.md) semantic collaboration | review | Call graph reveals dependencies, not who should own a policy | Forwarding wrapper vs distinct orchestration; labels insufficient | Which decisions does each collaborator own? |

## First queue

1. Preserve source names and ranges for keyed declarations: high precision and cheap because the mapping is already a compiler concern.
2. Publish CLI/LSP parity for the existing accessor Note: real baseline without another rule or exit-status behavior.
3. Trial keyed-forwarding as Note: useful actionable review question, but require measured precision.
4. Investigate generated module visibility only with explicit manifest boundaries. Track runtime-dispatch and identical-body as review until evidence identifies a sufficiently precise structural check.

## Interfaces and verification targets

The [CLI entry point][cli] uses compiler inspection and shows file/start position, diagnostic code, severity and text. Notes alone do not change the exit status. The [LSP path][lsp] publishes source ranges and codes, and can also mirror cross-module diagnostics at the first import. Compare the canonical source record once when importer and imported files are both open; check whether a separate import summary is useful without treating it as another finding. The current mirror code does not copy the stable code; this is a source observation, not a reproduced duplicate Note. Preserve the [tested editor suppression][docmask] of live `missing-docs` warnings; this must not suppress CLI warnings or std doc-gate errors. Compare ranges in a common coordinate system and expose the same rule documentation URI, using LSP diagnostic metadata where available.

Replay complete and partially edited source, resolved imports (including aliases), test mode and generated modules. Record positive, negative and boundary behavior, false findings and known deliberate omissions. Separate tuning examples from held-out repositories. Measure one file, a project and a warm editor edit against the pinned baseline before proposing budgets or escalating severity [#1636]. The matrix records source and test evidence; it does not imply all upstream routes or corpus programs were replayed.

Implementation queue: [parent #1632](https://github.com/Okkama-lang/okkama/issues/1632), [CLI/LSP #1633](https://github.com/Okkama-lang/okkama/issues/1633), [source names #1634](https://github.com/Okkama-lang/okkama/issues/1634), [forwarding #1635](https://github.com/Okkama-lang/okkama/issues/1635), [quality, cost and docs #1636](https://github.com/Okkama-lang/okkama/issues/1636), [generated boundaries #1637](https://github.com/Okkama-lang/okkama/issues/1637).


[lint]: https://github.com/Okkama-lang/okkama/blob/d5a96bc740f12b845025eb69da9998bfd0997fd7/okkama-rs/crates/okkama-compiler/src/ide/lint.rs
[accessor-tests]: https://github.com/Okkama-lang/okkama/blob/d5a96bc740f12b845025eb69da9998bfd0997fd7/okkama-rs/crates/okkama-compiler/src/ide/tests.rs#L567-L724
[enum]: https://github.com/Okkama-lang/okkama/blob/d5a96bc740f12b845025eb69da9998bfd0997fd7/okkama-rs/crates/okkama-compiler/src/ide/tests.rs#L541-L563
[hidden]: https://github.com/Okkama-lang/okkama/blob/d5a96bc740f12b845025eb69da9998bfd0997fd7/okkama-rs/crates/okkama-compiler/src/ide/tests.rs#L521-L538
[cli]: https://github.com/Okkama-lang/okkama/blob/d5a96bc740f12b845025eb69da9998bfd0997fd7/okkama-rs/crates/okkama-cli/src/main.rs#L938-L992
[lsp]: https://github.com/Okkama-lang/okkama/blob/d5a96bc740f12b845025eb69da9998bfd0997fd7/okkama-rs/crates/okkama-cli/src/lsp.rs#L516-L549
[docmask]: https://github.com/Okkama-lang/okkama/blob/d5a96bc740f12b845025eb69da9998bfd0997fd7/okkama-rs/crates/okkama-cli/src/lsp.rs#L1328-L1338
[once]: https://github.com/Okkama-lang/okkama/tree/d5a96bc740f12b845025eb69da9998bfd0997fd7/conformance/cases/L04-objects-roles-caps-successors/once.computed-once
[init]: https://github.com/Okkama-lang/okkama/tree/d5a96bc740f12b845025eb69da9998bfd0997fd7/conformance/cases/L04-objects-roles-caps-successors/ctor.missing-initialization
[caps]: https://github.com/Okkama-lang/okkama/tree/d5a96bc740f12b845025eb69da9998bfd0997fd7/conformance/cases/L04-objects-roles-caps-successors/caps.method-in-cap
[roles]: https://github.com/Okkama-lang/okkama/tree/d5a96bc740f12b845025eb69da9998bfd0997fd7/conformance/cases/L04-objects-roles-caps-successors/roles.nominal-only
[successor]: https://github.com/Okkama-lang/okkama/tree/d5a96bc740f12b845025eb69da9998bfd0997fd7/conformance/cases/L04-objects-roles-caps-successors/caps.snapshot-after-successor
[equality]: https://github.com/Okkama-lang/okkama/tree/d5a96bc740f12b845025eb69da9998bfd0997fd7/conformance/cases/L02-values-and-operators/equality.boundary-values
[fakes]: https://github.com/Okkama-lang/okkama/tree/d5a96bc740f12b845025eb69da9998bfd0997fd7/conformance/cases/L04-objects-roles-caps-successors/fakes.typed-state
[#1629]: https://github.com/Okkama-lang/okkama/issues/1629
[#1633]: https://github.com/Okkama-lang/okkama/issues/1633
[#1634]: https://github.com/Okkama-lang/okkama/issues/1634
[#1635]: https://github.com/Okkama-lang/okkama/issues/1635
[#1636]: https://github.com/Okkama-lang/okkama/issues/1636
[#1637]: https://github.com/Okkama-lang/okkama/issues/1637
[fake-missing]: https://github.com/Okkama-lang/okkama/tree/d5a96bc740f12b845025eb69da9998bfd0997fd7/conformance/cases/L04-objects-roles-caps-successors/fakes.missing-rejected
[throw-catch]: https://github.com/Okkama-lang/okkama/tree/d5a96bc740f12b845025eb69da9998bfd0997fd7/conformance/cases/L07-errors-cleanup-and-lifetimes/error-enum.throw-and-catch
[throw-reject]: https://github.com/Okkama-lang/okkama/tree/d5a96bc740f12b845025eb69da9998bfd0997fd7/conformance/cases/L07-errors-cleanup-and-lifetimes/throw.reject-non-error-object
