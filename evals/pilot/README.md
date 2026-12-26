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
