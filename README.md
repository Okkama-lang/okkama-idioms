# Okkama Idioms & Programming Model

This project develops a programming model for Okkama: how to design and evolve software using the language's actual semantics.

**Status:** M0 infrastructure is complete. Accepted idioms: [OI-001 — Behavioral Objects](idioms/OI-001.md), [OI-002 — Behavioral Autonomy](idioms/OI-002.md), [OI-003 — Valid by Construction](idioms/OI-003.md), [OI-004 — Semantic Constructors](idioms/OI-004.md), [OI-007 — Deferred Computation and Memoization](idioms/OI-007.md), [OI-009 — Minimal Representation Contracts](idioms/OI-009.md), and [OI-013 — Minimal Behavioral Contracts](idioms/OI-013.md). There are no canonical examples or installable skills here. Existing Okkama code and the draft style guide are inputs for discussion, not automatic precedent.

| Where | Purpose |
|---|---|
| [Philosophy](philosophy/README.md), [programming model](programming-model/README.md) | Questions and eventually approved principles |
| [Rules](rules/README.md), [idioms](idioms/README.md), [anti-patterns](anti-patterns/README.md) | Guidance with explicit scope and approval |
| [Proposals](proposals/README.md), [decisions](decisions/README.md) | Proposals and the author's decision record |
| [Corpus](corpus/README.md) | Verified examples, after the 0.8 pilot |
| [Effective Okkama](effective-okkama/README.md), [agent skill](skills/okkama/README.md) | Future derivatives of approved sources |
| [Evaluation](evals/README.md) | Independent evaluation; no results yet |

Track the work on the [project board](https://github.com/orgs/Okkama-lang/projects/2) (organisation members) or in the public [milestones](https://github.com/Okkama-lang/okkama-idioms/milestones).

Start with the [open questions](programming-model/open-questions.md), [governance](GOVERNANCE.md), [source inventory](validation/sources.md), and [roadmap](ROADMAP.md). Submit new material using the [templates](templates/README.md). Run `python3 tools/validate.py` and `python3 -m unittest discover -s validation -v`.

New material in this repository uses [MIT](LICENSE), matching the practical Okkama template. Upstream sources retain their existing licences; this repository links to them rather than importing them.
