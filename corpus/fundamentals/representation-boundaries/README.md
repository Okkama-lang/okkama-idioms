# Cross Representation Boundaries Early — candidate corpus

These eight examples evaluate [PROP-0001 / OI-066](../../../proposals/PROP-0001.md).
They are proposed candidates, not a normative interpretation or a canonical
pilot. Convert where the owner knows both the information and the intended
representation. The consumer still owns its operation and whatever mapping
depends on its own context.

| Example | Question answered |
| --- | --- |
| [EX-0176](typed-insert/EX-0176.md) | Which conversions can leave a real typed INSERT call site? |
| [EX-0177](repeated-writes/EX-0177.md) | When can two statements share a mapping without sharing their operation? |
| [EX-0178](two-views/EX-0178.md) | When do a report and a database need different caps? |
| [EX-0179](private-refactor/EX-0179.md) | Can a fixed consumer outlive its supplier's private layout? |
| [EX-0180](null-and-range/EX-0180.md) | How do SQL NULL, empty text, literal sentinel text, zero and integer limits stay distinct? |
| [EX-0181](inward-decoding/EX-0181.md) | Where do external row values acquire controlled domain meaning? |
| [EX-0182](unknown-target/EX-0182.md) | When is encoding properly owned by the consumer? |
| [EX-0183](representation-not-effect/EX-0183.md) | How do representation access and writing remain distinct? |

EX-0176 uses the public [Renewal F-10 excerpt](https://github.com/Okkama-lang/okkama/issues/1502);
the local unversioned corroborating Ledger source is identified by SHA-256
`7967fd38ada4cb221a503ae2752321a3fc0fa4a4cc1e617170ca164b6df031c8`,
and Plan source by `b546b498465e8d107e665455b186f51a93d7cb25ea25a5a6605988d574f6a519`.
This is a focused standalone reproduction, not a test of all Renewal behavior.
The benchmark is not code length alone: the approach removes repeated decisions
where a target contract is shared. Essential parameter types, ordering, SQL
and resource effects remain explicit.

## Replay

Use the [official Okkama 0.8.2 macOS arm64 release kit](https://github.com/Okkama-lang/okkama/releases/tag/v0.8.2);
the 0.8.2 compiler/Sparrow and bundled stdlib are tested together. For exact
provenance see [VERIFICATION.md](VERIFICATION.md). From the repository root:

```sh
KIT=/absolute/path/to/okkama-0.8.2-macos-aarch64
python3 tools/check-representation-boundaries.py \
  --okkama "$KIT/bin/okkama" --sparrow "$KIT/bin/sparrow" \
  --stdlib "$KIT/lib/okkama/std"
python3 tools/validate.py
python3 -m unittest discover -s validation -v
```

The manifest names every independent stdout oracle and physical source
combination. Each positive build is checked, compiled and verified as bytecode,
then replayed through source and bytecode in both Sparrow modes. The isolated
compiler rejection and legal counterpart are not part of the functional
assemblies. This matrix does not assert support on other versions or platforms.
