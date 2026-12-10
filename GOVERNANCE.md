# Governance

## Responsibilities

The language author and their theoretical collaborator develop the programming model. The author has final authority over every normative decision. Maintainers organise work, manage issues and milestones, and run checks. Implementers and reviewers may propose and challenge material but may not declare it normative. The implementer of an example is never its sole reviewer.

## Source hierarchy

1. Official language specification.
2. Approved principles.
3. Approved programming model.
4. Approved rules.
5. Approved idioms and anti-patterns.
6. Verified canonical code.
7. Derived guides and skills.

A conflict goes back to the author. Compiler behaviour may be evidence, not by itself a normative design decision; draft guides, the stdlib, other languages, and Elegant Objects have no independent normative standing here.

## Workflow

1. Open an issue and submit a proposal with sources, options, and a counterexample. Use a stable ID; do not recycle it.
2. Discuss and review. Record objections and what would change the recommendation.
3. The author explicitly approves, rejects, or defers. Link the public decision and the exact record revision in `decisions/`. A maintainer checks that the link really contains the author's decision, and that it covers the exact revision. YAML or JSON alone is not proof of consent.
4. Mark approved material normative only after that review. Substantive edits reset approval; an old accepted revision stays traceable. Supersession keeps the old ID and links both directions.
5. Example specification, implementation, real compiler and functional checks, then independent idiomatic review. Classify compiler rejection cases separately. Never confuse a compiler guarantee with methodological advice.

Lifecycle: `proposed → under-discussion → reviewed → approved / rejected / deferred → superseded`. Canonical is a separate example classification. The initial mechanical gate refuses all canonical examples until an exact Okkama 0.8 compiler/stdlib replay gate exists.
