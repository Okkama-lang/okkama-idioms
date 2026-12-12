# OI-028 candidate verification and independent review

## EX-0078 author-side correction

**Corrected implementation:** [`f1dcd199d048a84d7c418e46d313f88fb6e5e8e9`](https://github.com/Okkama-lang/okkama-idioms/commit/f1dcd199d048a84d7c418e46d313f88fb6e5e8e9). This follow-up supersedes the earlier EX-0078 disposition below only. The other seven scenarios are unchanged.

The author-side review identified a forwarding-only `NotificationService`. The revised `consumer.ok` invokes `BookingDelivery.deliver_update` directly. One physical entry source exercises both preferences at the same role-typed call site; only `DeliveryComposition` interprets the enum. The original discriminator-based program, both delivery implementations, and the independent two-line oracle are unchanged. The two separate role-based entry fixtures were collapsed into one assembly; both routes still have to run and match their own line in the oracle.

| Okkama / Sparrow / bundled stdlib | Source checks | Builds | Bytecode checks | Exact stdout (JIT / interpreter) | Semantic rejections |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0.7.4 | 15 | 15 | 15 | 15 / 15 | 3 |
| 0.7.5 | 15 | 15 | 15 | 15 / 15 | 3 |

The full matrix passed again on macOS arm64; the validator checked 97 records and all 10 validation unit tests passed. The revised physical `consumer.ok` has SHA-256 `c40c3dcef8b9b39e90ee08718e831a8d125c94aef51df314fc8a0c3eca00336c`.

**Independent follow-up, OI-IR-10:** no blockers on the corrected source SHA. The reviewer checked the scoped diff, replayed a fresh archive on both toolchains, and confirmed that replacing the SMS preference with a second email compiles but fails the exact two-line oracle in both Sparrow engines on both releases. No Linux or 0.8 replay was performed.

## Original verification, before the EX-0078 correction

**Reviewed implementation:** [`56f1f2751c45648c9d4b9bd581bf9bddc46b7f0f`](https://github.com/Okkama-lang/okkama-idioms/commit/56f1f2751c45648c9d4b9bd581bf9bddc46b7f0f). This evidence is recorded separately from the reviewed source revision.

## Replay

The [manifest](replay.json) records the assemblies, fixed stdout oracles, and isolated diagnostics. Both runs used checksum-verified official archives on macOS 27.2.1 arm64 and each release's bundled standard library. See the [archives and reproduction commands](README.md#reproduce).

| Okkama / Sparrow / bundled stdlib | Source checks | Builds | Bytecode checks | Exact stdout (JIT / interpreter) | Semantic rejections |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0.7.4 | 16 | 16 | 16 | 16 / 16 | 3 |
| 0.7.5 | 16 | 16 | 16 | 16 / 16 | 3 |

EX-0072 rejects a correctly spelled raw string where the imported storage action requires `WriteMode`. EX-0073's independent negative specimens reject an extra field on approval and a missing field on rejection. The runnable negative designs remain distinct from these compiler specimens. The repository validator checked 7 templates and 97 catalogue records, and all 10 validation unit tests passed.

| Shared physical source | SHA-256 |
| --- | --- |
| EX-0078 `consumer.ok`, unchanged across email and SMS entry assemblies | `b2a3f5998f325a1c1add5944e735309d14e244c29870cea566d63fbb5bc8a958` |
| EX-0078 `delivery.ok` in both role-based assemblies | `9bb1f4eceb2790cbeafb7fccfb2d8f0bd201272cea908889e59891362fa0c273` |
| EX-0078 `fixtures.ok` in all three assemblies | `ebcb5991e94fd5d439d514274a4dbaeb1032a0df787cbbb6e13bc7ba3b6275d5` |
| EX-0079 `publication.ok` shared by the Boolean and editorial assemblies | `1f51871ba9113c7e1feccf75cd0fad21dbcfe1b272d106291da7d3f3492fb906` |

Disposable compiling controls were detected by the checked-in oracles in both engines on both releases: allow creation over a present empty file (0072); accept zero compensation at intake (0073); admit a 101% discount and change the fixed-discount ceiling (0074); exclude the last grace day and allow resuming a cancelled subscription (0075); release a pending order (0076); omit the right additive identity (0077); select email in the SMS assembly (0078); keep the embargo active on its release day (0079). No incorrect variants from these checks are committed.

## Independent architectural review

**Reviewer OI-IR-10:** independent OpenAI architecture reviewer, not an implementer. **Disposition:** no blockers. The reviewer replayed a fresh archive of the exact commit above, independently reproduced both release matrices including the three diagnostics, verified EX-0078's shared consumer hash, ran the validator and 10 unit tests, and independently tested the compiling controls for 0075, 0077, 0078 and 0079.

- **EX-0072 / EX-0073:** The protocol still accepts wire text, but typed storage does not. The prior assessment object is valid by construction; variants remove incompatible field combinations, and the revised example explicitly limits primitive payload validation to the intake boundary.
- **EX-0074 / EX-0075:** The discount objects own real pricing behavior; caps describe offer terms without turning catalogue rendering into pricing dispatch. The subscription owns the grace rule and valid immutable lifecycle transitions.
- **EX-0076 / EX-0077:** Payment consumers independently decide fulfillment, notification, and reporting without re-deciding payment; the evaluator, formatter, and simplifier interpret one AST for different purposes. Simplification changes structure without folding the whole tree into a literal.
- **EX-0078 / EX-0079:** The shared delivery consumer sees a role only; preference selection remains at composition. The Boolean and detailed publication results serve distinct consumers, and the Boolean derives from the same assessment rather than restating its date and approval rules.

No Linux or Okkama 0.8 replay, external service effects, or canonical classification is claimed. Canonical promotion still requires the pinned 0.8 gate and author acceptance.
