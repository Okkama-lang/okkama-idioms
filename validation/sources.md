# Source inventory and compatibility

- [Official language reference, v0.7.4](https://github.com/Okkama-lang/okkama/blob/v0.7.4/docs/agents/language.md): records supported semantics and the compiler/test entry points. The official core repository is the source of truth when a methodological claim concerns language behaviour.
- [Draft style guide, v0.7.4](https://github.com/Okkama-lang/okkama/blob/v0.7.4/docs/agents/style.md): already distinguishes compiler, lint, and review. It is an input, not this project's approval ledger.
- [Stdlib, v0.7.4](https://github.com/Okkama-lang/okkama/tree/v0.7.4/std), [conformance](https://github.com/Okkama-lang/okkama/tree/v0.7.4/conformance) and [release workflows](https://github.com/Okkama-lang/okkama/tree/v0.7.4/.github/workflows): track interfaces, diagnostic contracts and tool provenance separately.
- [Clean Template](https://github.com/Okkama-lang/okkama-clean-template): its smoke script uses `blade run -- ...`; that confirms one real tool entry point, not idiomatic status.
- [Research methodology](https://github.com/Okkama-lang/okkama-research/tree/main/methodology): reuse preregistration and result-reporting conventions later; do not import task solutions or reopen paused research.
- [Agent Skills specification](https://agentskills.io/specification): consult at packaging time. M0 intentionally does not provide an installable `SKILL.md`.

These links audit the available ecosystem only. The future replay runner must record an exact released 0.8 version, immutable compiler and stdlib references, checksums, platform and invocation. Confirm compiler, test and diagnostic commands from that release before writing the runner. No compiler, runtime benchmarks, or corpus ran for M0.
