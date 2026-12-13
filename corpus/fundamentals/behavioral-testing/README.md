# Behavioral Testing — candidate examples

[OI-061](../../../idioms/OI-061.md) concerns unit tests of what objects
promise publicly. A unit can be one object or a meaningful composition.
Use actual collaborators when useful and contract-faithful fakes when
isolation is useful; neither technique is mandatory. Results can be
decisions, typed failures, valid successors or meaningful effects. These
examples do not prescribe integration or end-to-end test architecture,
a particular school of unit testing, coverage targets, or a testing pyramid.
A unit test against a fake does not establish operational integration with
its real counterpart.

| Example | Concern |
| --- | --- |
| [EX-0166](public-contract/EX-0166.md) | Verify decisions at public contract boundaries |
| [EX-0167](hidden-actions/EX-0167.md) | Change hidden action decomposition without changing tests |
| [EX-0168](hidden-objects/EX-0168.md) | Replace hidden collaborators without exposing them |
| [EX-0169](representation-independence/EX-0169.md) | Preserve allocation behavior across array and map storage |
| [EX-0170](construction-and-failure/EX-0170.md) | Assert recoverable typed failures and valid construction |
| [EX-0171](successors/EX-0171.md) | Observe both immutable predecessor and successor |
| [EX-0172](real-collaborators/EX-0172.md) | Test a composition using real deterministic objects |
| [EX-0173](semantic-fakes/EX-0173.md) | Isolate an external capacity contract using a native fake |
| [EX-0174](observable-effects/EX-0174.md) | Test a dispatch effect rather than incidental interactions |
| [EX-0175](unchanged-suite/EX-0175.md) | Preserve a pricing suite across a substantial redesign |

## Replay

Use the [pinned development toolchain](REVIEW.md) and run from the
repository root:

```sh
python3 tools/check-behavioral-testing.py --okkama /path/to/okkama --sparrow /path/to/sparrow --stdlib /path/to/std
python3 tools/validate.py
python3 -m unittest discover -s validation -v
```

Repeat `--case EX-0175` with any scenario ID to limit the replay. One physical
`tests.ok` is supplied to both implementations wherever there are alternatives;
replay records the suite hash. The fixed expectations are native assertions
in that file, supported by each scenario's documented policy. The runner also
enforces the exact discovered test names and outcomes, including absence of
skips, independently specified in [the manifest](replay.json).

For example, with the pinned tools on PATH:

```sh
export OKKAMA_STDLIB_DIR=/path/to/std
d=corpus/fundamentals/behavioral-testing/unchanged-suite
okkama check -t "$d/before.ok" "$d/tests.ok"
okkama run -t --report json "$d/before.ok" "$d/tests.ok"
okkama build -t "$d/before.ok" "$d/tests.ok" -o /tmp/okkama-oi061-example.spb
sparrow check /tmp/okkama-oi061-example.spb
sparrow test /tmp/okkama-oi061-example.spb
```

Test mode is explicit: ordinary execution calls `main`, not the test runner.
The corpus uses module-level native tests and separate production source;
the replay separately probes that distinction for source and bytecode.
Source reports use the native JSON report; on this pin `sparrow test` reports
named tests as text. The replay checks both formats in the default JIT and
with `SPARROW_CORE_INTERPRET=1`. Negative controls are disposable source
edits declared in the manifest: they must pass source, build and bytecode
checks then fail only the stated native tests with the stated assertions.
They are not alternate checked-in implementations and are not evidence
that a compiler rejection detects a semantic defect.

Catalogue status remains proposed and the examples are candidates.
This replay does not change the stable or canonical gates.
