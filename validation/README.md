# Validation

Run `python3 tools/validate.py` and `python3 -m unittest discover -s validation -v`. No network or external Python dependencies are required. Schemas use a small documented JSON Schema subset (object/property declarations, required, type, enum, pattern, minLength, minItems, uniqueItems, items). The checker implements that subset and rejects unsupported keywords instead of silently skipping them.

The checker enforces record shape, unique IDs, reference resolution, status/approval pairing, and rule-to-principle traceability. It rejects canonical examples outright in M0. A later 0.8 gate must verify checksum-pinned compiler and stdlib, compile, compare functional and expected-diagnostic results, and require independent review evidence before enabling canonical classification. The current CI is deliberately not called corpus verification or proof of owner approval.

## Diagnostic coverage

[Idioms and user-code diagnostics](idiom-lint-coverage.md) maps the accepted catalogue to compiler guarantees, lint checks, review and conventions. It is a development roadmap, not a canonical corpus gate.
