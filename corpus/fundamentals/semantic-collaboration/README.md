# Semantic Collaboration — candidate examples

These examples accompany [OI-065 — Semantic Collaboration](../../../idioms/OI-065.md), whose normative text is accepted. They are not canonical and do not advance the stable replay gate.

A composite is justified by the behavior lost if it is removed, not by the number of collaborators or the presence of state. The cases distinguish direct collaboration, constituent composition, operation-level coordination across independent models, and composition of observations. These are alternatives, not mandatory layers.

| Example | Concern |
| --- | --- |
| [EX-0100](direct-collaboration/EX-0100.md) | Direct collaboration without an intermediary |
| [EX-0101](constituent-composition/EX-0101.md) | Constituent composition |
| [EX-0102](stateless-booking/EX-0102.md) | Collaboration without independent state |
| [EX-0103](composite-checkout/EX-0103.md) | Composite checkout |
| [EX-0104](interrupted-collaboration/EX-0104.md) | Interrupted collaboration and successor consumption |
| [EX-0105](order-fulfillment/EX-0105.md) | Order fulfillment |
| [EX-0106](cancellation-compensation/EX-0106.md) | Cancellation and compensation |
| [EX-0107](subscription-renewal/EX-0107.md) | Subscription renewal |
| [EX-0108](atomic-transfer/EX-0108.md) | Collaboration within an atomic boundary |
| [EX-0109](non-atomic-dispatch/EX-0109.md) | Collaboration without global atomicity |
| [EX-0110](customer-overview/EX-0110.md) | Composite customer overview |
| [EX-0111](financial-closing/EX-0111.md) | Financial closing and reporting |
| [EX-0112](persistent-process/EX-0112.md) | Persistent collaborative process |
| [EX-0113](composite-of-composites/EX-0113.md) | Composition of composite objects |
| [EX-0114](shared-application-interfaces/EX-0114.md) | Shared collaboration across interfaces |
| [EX-0115](overgrown-service/EX-0115.md) | Refactoring an overgrown application service |

Replay from the repository root with the [pinned build and matching stdlib](REVIEW.md):

```sh
python3 tools/check-semantic-collaboration.py --okkama /path/to/okkama --sparrow /path/to/sparrow --stdlib /path/to/std
python3 tools/validate.py
python3 -m unittest discover -s validation -v
```

Repeat `--case ID` to select cases, for example `--case EX-0104 --case EX-0112`. Each persistence replay opens the same on-disk stores in separate processes; the four engine/entry combinations use separate working directories. Positive examples run in ordinary mode (no `-t`). The intentional successor-consumption rejection is separate from the runnable alternatives. Code behavior, compiler diagnostics, and architectural ownership require different evidence.

The fakes describe deterministic sequential contracts, not universal guarantees of a real provider. Local database rollback, compensating actions, partial dispatch, and an unknown external acknowledgement have distinct semantics; none implies global atomicity or automatic retry safety.
