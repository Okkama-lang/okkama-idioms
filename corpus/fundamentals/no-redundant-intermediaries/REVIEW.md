# OI-060 candidate verification and independent review

**Reviewed implementation:** [`e92ce1298124a7ce2e9bf1c6d3012d2c510e0802`](https://github.com/Okkama-lang/okkama-idioms/commit/e92ce1298124a7ce2e9bf1c6d3012d2c510e0802). The review record is separate from that source revision.

## Replay

The [manifest](replay.json) records the exact assemblies and fixed stdout oracles. Both runs used official checksum-verified Mac arm64 archives and matching bundled stdlibs. See the [reproduction commands and archive digests](README.md#reproduce).

| Okkama / Sparrow / bundled stdlib | Source checks | Builds | Bytecode checks | Exact stdout (JIT / interpreter) |
| --- | ---: | ---: | ---: | ---: |
| 0.7.4 | 14 | 14 | 14 | 14 / 14 |
| 0.7.5 | 14 | 14 | 14 | 14 / 14 |

The repository validator checked 7 templates and 105 catalogue records. All 10 validation tests passed. The architecturally redundant alternatives are deliberately compilable: there are no compiler-rejection specimens.

| Shared physical source | SHA-256 |
| --- | --- |
| EX-0080 `consumer.ok` | `ddb4fe9065717a29c19f26be533daf1801e3312f714dfe9c546131ff23c0c0f4` |
| EX-0081 `consumer.ok` | `03bf92ae8e757ae17178004f8b926b375cd0c095e0c7d712550c14025b7cbe39` |
| EX-0082 `label.ok`, includes one shared trial for factory and direct construction | `ebf12d5376ba314acc21d509b4293b36cc442f856975735007891cdb43c6d874` |
| EX-0084 `consumer.ok`, one role-typed probe for all three delivery variants | `aab063dddacd4c2dc2a79aeedc293fd91178f09d328098056f1b7e9d2a590601` |
| EX-0085 `statement.ok` | `efe51ab18bad69aa7be4ca934d95ac236ad33bf52845059f3a6a65eae925c64a` |

Four disposable compiling controls disagreed with the committed oracles in both Sparrow modes on both releases: resolve the staffed-counter configuration to a locker (EX-0082), use the wrong protocol event version (EX-0083), audit before delivery (EX-0084), and deliver stale content before preparation (EX-0085). They are not committed. Equal outputs in the pass-through comparisons verify behavior preservation, not responsibility ownership.

## Independent architectural review

**Reviewer OI-IR-11:** independent OpenAI architecture reviewer, not an implementer. **Disposition:** no blockers. The reviewer replayed a fresh archive of the pinned commit, reproduced both complete release matrices and repository checks, and verified that the shared consumers are physical files, not copies.

- **EX-0080/81:** Request and result forwarding, action renames, and exposing both collaborators through one facade contribute no independently meaningful policy. Removing them preserves the established role interactions; lookup and inventory retain their own rules.
- **EX-0082/83:** The direct constructor loses no policy. The configured setup, by contrast, interprets an external mode, chooses a behavioral collaborator, and rejects unknown configuration. The one-call adapter owns the protocol event and routing translation; the local endpoint merely observes its arguments.
- **EX-0084/85:** Identity forwarding contributes nothing. Audited delivery records only successful deliveries without owning transport. Statement dispatch owns preparation before delivery and skips delivery on preparation failure; neither statement representation nor transport moves into orchestration.

The reviewer independently removed the audit call in a disposable copy. The altered source compiled and matched the ordinary delivery oracle, but failed the separate audit oracle on both releases in JIT and interpreter. This is not evidence of transactional auditing or external delivery confirmation.

No Linux or Okkama 0.8 replay, canonical promotion, or author acceptance is claimed.
