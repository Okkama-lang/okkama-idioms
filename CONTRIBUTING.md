# Contributing

Write English text and code comments. Open an issue before a substantial change and attach evidence, counterexamples, versions, dependencies and a test or review plan. Use a branch and PR. For an unapproved record, use `proposed`; do not edit the approval ledger on behalf of the author.

Use a Markdown document and adjacent `*.meta.json` under the relevant catalogue. Keep the original problem and its oracle independent of a proposed implementation. Test rejected language constructs separately from ordinary design alternatives. New compiler behaviour or language semantics belongs in a separate core issue, not a silent change to a rule here.

Run `python3 tools/validate.py` and `python3 -m unittest discover -s validation -v`. Describe what was actually checked and what still needs human review.
