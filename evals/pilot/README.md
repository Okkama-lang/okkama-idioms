# Design Calibration Corpus: offline rehearsal

First tooling slice of [#55](https://github.com/Okkama-lang/okkama-idioms/issues/55).
It uses Python 3.9+ and its standard library on macOS/Linux.

```sh
python3 evals/pilot/runner.py run --out /tmp/okkama-pilot-rehearsal
python3 evals/pilot/runner.py report --out /tmp/okkama-pilot-rehearsal
python3 -m unittest discover -s evals/pilot
```

The first command runs twelve synthetic packets against four synthetic profiles,
48 tasks. Each profile starts at a different quarter of the packet list. No model,
network, compiler or credentials are used. These packets are orchestration
fixtures, not the twelve buildable architectural candidates; their scores are not
reviews or author decisions.

Use a fresh directory to test a restart:
```sh
python3 evals/pilot/runner.py run --out /tmp/okkama-pilot-restart --limit 2
python3 evals/pilot/runner.py run --out /tmp/okkama-pilot-restart --inject interrupt  # returns 75
python3 evals/pilot/runner.py run --out /tmp/okkama-pilot-restart
```

The result is 47 completed and one unknown. The run lock excludes concurrent
writers. The recorded reservation precedes submission, so even a lost
acknowledgement is not silently retried. The simulator can inject an outage,
timeout or invalid JSON on the next new attempt. These are fixture outcomes, not
claims about provider behaviour. No unsuccessful outcome receives a score.
`--limit` bounds new attempts per invocation; zero only materialises the plan.
The immutable `--budget` bounds all attempts in the run across resumes, including unknowns; changing it requires a separate directory. Changed packets also require a separate directory. The report command reads the
manifest and persisted outcomes without taking new attempts.

An optional local `--packets` JSON list must contain twelve entries, each
with exactly `brief` and `files` (relative display name to source text).
Prepare it from a reviewed source allowlist; do not copy author labels, test
keys, family IDs, provenance, or other reviewers' findings into these strings.
The runner passes no extra metadata into packets, but it cannot recognise
identity clues in arbitrary text. Keep private packets and run directories
outside the public repository.

The earlier local Python prototype demonstrated live adapters and cross-review
on fixtures. This slice borrows its atomic record/resume approach but does not
publish the older experiment task, source fixtures, or executable adapters.
The separate synthetic no-self cross-review excludes one assigned fixture author
per case (36 tasks):
```sh
python3 evals/pilot/runner.py run --cross --out /tmp/okkama-pilot-cross
```
Completed simulated routes emit two labelled events, `read_help` and
`read_guide_section`, gathered into `routes.jsonl` by both run and report.
These are not measured command invocations.
Live execution, real cost limits, instrumentation of real CLI commands, author
adjudication and real-model blind cross-review are not implemented here.

## RC1 readiness (still offline)

Rehearse the entire matrix and regenerate reports without model calls:

```sh
python3 evals/pilot/runner.py run --out /tmp/calibration-rehearsal
python3 evals/pilot/runner.py report --out /tmp/calibration-rehearsal
```

For a private rehearsal, add `--packets PRIVATE_PACKETS --scales PRIVATE_SCALES`
to **every** run or resume. The latter is a twelve-element JSON array; each item
is 2 or 10, in packet order. These values affect score parsing, never packet
content. Use a fresh private output directory if changing the corpus or scales.
The output directory contains private source and raw responses when supplied
with private inputs; do not put it in a repository. A process interruption after
dispatch leaves the attempt unknown, and both unknown and failed attempts count
against the immutable attempt cap. No automatic retries.

Compare with a private author registry after the run, separately from provider
inputs:

```sh
python3 evals/pilot/adjudicate.py --out PRIVATE_OUT --approvals PRIVATE_APPROVALS
```

The registry is bound to the entire corpus fingerprint and validated by packet
digest. Unapproved packets, including those returned for revision, are excluded.
N/A and insufficient evidence (`IE`) are separate from scores and execution
failure. Numeric agreement is not agreement in reasoning. Optional
`--reasons` takes a private JSON map from attempt ID to independently assigned
`sound`, `unsound`, or `insufficient`. Unreviewed reasons remain unreviewed.
Comparison with synthetic outputs never establishes normative accuracy.

`providers.py` outputs a **non-executable readiness plan** and decodes raw
provider transcript fixtures. It selects four explicit slugs, no fallbacks,
and high effort; it does not contact a provider or prove entitlement. The
caller's eventual execution boundary must record unmodified stdout and stderr,
exit status, usage, and executed guide calls before parsing. Claude parser
requires the observed assistant model to match; Codex emits execution and token
usage events, and an explicitly requested model is not a serving-model
attestation. A shell-looking string in a response is not evidence of an executed
guide operation. The offline runner's navigation records remain marked simulated.

```sh
python3 evals/pilot/providers.py --claude /absolute/path/to/claude \
  --codex /absolute/path/to/codex --workspace /absolute/new/workspace \
  --claude-budget 0.10
```

The number in this planning example is illustrative, not a quote, consent, or
guaranteed billed cap. This outputs 12 cases × 4 profiles, maximum sequential
parallelism of one. A future live driver needs fresh per-attempt OS-level
confinement where neither the provider shell nor its subprocesses can read
siblings, private adjudication files, or unrelated user data; a fresh cwd and
a no-resume flag are not enough. A signed-in account and a model in a local
catalog are not evidence that a live request would accept it. No observed
token counts are yet available for a budget estimate, and the Codex CLI does
not advertise a per-invocation USD cap. Do not use the plan as a launch
command until those controls have been verified and the author specifically
authorizes the live run.

Exercise the allowlisted navigation gateway independently of all providers:

```sh
python3 evals/pilot/guide.py --okkama /absolute/pinned/okkama \
  --sha256 VERIFIED_BINARY_SHA256 --trace /absolute/private/guide.jsonl \
  --job standalone-smoke -- evaluate D-08
```

This actually executes the pinned binary and logs the command selector, exit
status, timeout and output digests. It accepts allowlisted guide routes, not
arbitrary commands. A standalone smoke does not show that a model selected
the route. Provider integration must keep this trace separate from synthetic
navigation and stop unlogged alternate paths to the same guide.

To exercise the transcript boundary with an already captured **synthetic**
fixture, use `python3 evals/pilot/providers.py ingest-fixture --profile opus
--input FIXTURE_JSONL --out NEW_PRIVATE_JOB_DIR`. This fails if the job
directory already exists. Raw bytes are persisted before decoding and are
retained even on malformed output. This command is not a live-run importer or
a substitute for the attempt ledger. The Claude plan leaves tools disabled
until a confined and traceable guide transport is verified.

## Four-profile subscription smoke

`smoke.py` accepts only the built-in greenhouse fixture. It never reads the
corpus or author keys. It reserves a profile durably before launching the
transport, runs sequentially, and does not retry any reserved profile, even an
empty reservation after interruption. Keep one owner-private output directory
for the entire series. A new directory means a different series, not a retry.
Results include initial and requested model information, stdout/stderr hashes,
the provider transcript's observed identity, usage (when disclosed), and the
separately written guide events. No USD charge is inferred from transcript usage.

```sh
python3 evals/pilot/smoke.py run --out "$PRIVATE_RUN"
python3 evals/pilot/smoke.py report --out "$PRIVATE_RUN"
```

Without a trusted preflight and transport, the first command records four
skipped profiles and starts none. Report only replays persisted state.
A separately certified transport may be supplied with `--transport` (absolute
executable) and `--preflight` (directory of operator-controlled files).
There is no bundled automatically trusted live launcher. Each
`<profile>.json` is an owner-only, non-symlink file containing `profile`, the
exact `model`, `effort: "high"`, the canonical absolute `run_directory`,
`billing: "included_only"`,
`supplemental_usd: "0"`, `isolation: "guide_only_verified"`, UTC ISO-8601
`verified_at` (15-minute validity), `transport_sha256`, `guide_commit`, and
`guide_sha256`. These assertions record evidence checked outside this program;
the JSON does not prove provider billing or OS isolation. Issue gates only for
one series at a time. Never issue one on
the basis of CLI authentication, a zero credit balance alone, or a read-only
project directory.

Trusted transport interface: arguments are profile, exact model, effort, and
absolute parent-private route journal path. Input is one synthetic prompt on
stdin; provider-native stdout/stderr are captured unmodified. The transport
must keep the route destination out of the model's filesystem and bind the
trusted logging gateway to this attempt; text printed by the model is not a
guide event. The trusted process confines provider tools and owns authentication
separately. A trace is accepted only from the journal and only with a successful
logged pinned `okkama agents evaluate D-08`. Example transport in tests is
synthetic, not a certification or proof of zero additional costs.

Full 12×4 execution is deliberately unavailable. To create its offline-only
48-slot plan after verifying the approved digest and scales, without
dispatching even simulated attempts:

```sh
python3 evals/pilot/runner.py run --packets "$PRIVATE_PACKETS" \
  --scales "$PRIVATE_SCALES" --limit 0 --budget 48 --out "$PRIVATE_PLAN"
```

The minimal stdio MCP server `guide_mcp.py` exposes only `read_d08` (empty
arguments). Its trusted launcher supplies the pinned binary and expected
SHA-256, the parent-owned trace path and the opaque attempt ID. The
authenticated provider tool inventory and process confinement must still be
verified independently. Do not put this server or its trusted settings under
the control of the reviewing model.
