# Semantic Fakes — OI-064 candidates

A fake is useful when it can honor the interaction that its consumers depend on. This corpus checks ordinary application behavior first, then asks which operational guarantees an alternative can actually provide. See [the idiom](../../../idioms/OI-064.md) and [Deferred Infrastructure Decisions](../../../programming-model/deferred-infrastructure-decisions.md).

| Example | Design question |
|---|---|
| [EX-0091](session-storage/EX-0091.md) · Session Storage | Can sign-in dependent behavior be built against a deterministic storage contract? |
| [EX-0092](order-storage/EX-0092.md) · Order Storage | Can the same immutable order workflow run with an embedded map fake and SQLite? |
| [EX-0093](cache/EX-0093.md) · Cache | Can a consumer distinguish a miss from a real cached value, including at expiry? |
| [EX-0094](inventory/EX-0094.md) · Inventory | Does the fake reserve and release stock without violating availability? |
| [EX-0095](payment-gateway/EX-0095.md) · Payment Gateway | Do repeat requests preserve idempotency without treating an unknown outcome as a decline? |
| [EX-0096](exchange-rates/EX-0096.md) · Exchange Rates | Does pricing keep its exact arithmetic and rounding policy when the rate source changes? |
| [EX-0097](application-composition/EX-0097.md) · Application Composition | Can environment-specific choices remain at the application boundary, with no silent fallback? |
| [EX-0098](behavioral-compatibility/EX-0098.md) · Behavioral Compatibility | Which expectations can one shared verifier check against two implementations? |
| [EX-0099](semantically-invalid-fake/EX-0099.md) · Semantically Invalid Fake | Can a compilable fake fail the same oracle its corrected variant passes? |

## Reproduce

Use matching tools and standard library from Okkama 0.9 development. Ordinary `Role.fake()` comes from [core #1494](https://github.com/Okkama-lang/okkama/issues/1494); it is not supported in ordinary code on 0.8.x. Run from the repository root:

```sh
python3 tools/check-semantic-fakes.py \
  --okkama /path/to/okkama --sparrow /path/to/sparrow --stdlib /path/to/std
python3 tools/validate.py
python3 -m unittest discover -s validation -v
```

Use `--case EX-0099` to replay just one example. The manifest names the sources and fixed stdout oracle for each assembly. EX-0099 also records the observed wrong output; replay requires that the bad fake compile and run, and that its output differs from the same correct oracle used for the repaired fake. No test-mode flags are used.

All entries are **proposed/candidate**. The 0.9 replay provides evidence for this corpus only; it does not change the stable 0.8 canonical gate. See [verification and review](REVIEW.md) for exact provenance.
