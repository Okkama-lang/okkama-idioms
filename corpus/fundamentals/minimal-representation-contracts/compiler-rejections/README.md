# Cap boundary controls

[Okkama's language reference, §3.13](https://github.com/Okkama-lang/okkama/blob/v0.7.5/docs/agents/language.md#313-caps) defines the `name is Type { body }` cap-field form and excludes `self`/owner actions in cap bodies. In [legal.ok](legal.ok) a listing printer reads one field from a valid projection; [expected.txt](expected.txt) pins its output. Each rejection changes only one field declaration, with the same module and caller.

| Specimen | Intended rejection |
| --- | --- |
| [reject-parameter.ok](reject-parameter.ok) | At 12:14, the parser rejects the parameter list: cap fields are not method declarations. This is a **grammar** restriction, not a semantic diagnostic. |
| [reject-self.ok](reject-self.ok) | At 12:27, the checker reports `self is not available inside a cap field`. The owner action exists, so the failure is the restricted receiver, not a missing action. |

These are targeted restrictions, not an exhaustive conformance suite. They neither test nor establish general effect-freedom. The separate [EX-0048](../representational-purity/EX-0048.md) shows a composed collaborator whose deterministic acquisition is still permitted in a cap.
