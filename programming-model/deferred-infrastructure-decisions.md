# Deferred Infrastructure Decisions

**Status:** Proposed programming-model recommendation

Start with the behavior an application needs. A session store, for example, can answer whether a session is still valid without the application deciding upfront where to store it. An in-memory store may let the team build the sign-in flow today; surviving a process restart is a separate requirement that may change the choice of store.

## A development sequence

1. Identify meaningful responsibilities and the invariants each object owns.
2. Use roles where consumers need a distinct behavioral contract. Define results and failure semantics before choosing a database, distributed cache, broker, or external API.
3. Supply a lightweight semantic fake where its operating limits fit. Use deterministic inputs for time, rates, or external outcomes where possible.
4. Develop domain behavior, workflows, interfaces, and behavioral tests against that contract.
5. Add concrete infrastructure when actual operations require it. Choose implementations in the application’s composition code; keep environment names and selection flags out of the domain.
6. Run the same behavioral checks against both implementations. Verify durability, transaction isolation, latency, and other operational properties separately where required.

This sequence is optional. If acknowledgement already means that a write survives restart, an in-memory store cannot stand in for the required durable implementation. Likewise, a required provider that fails to initialize must surface the failure; substituting a fake can turn a failed operation into a misleading success.

A fake can remain useful for local development, demos, prototypes, or embedded uses. Document where its guarantees hold: for example, one process and sequential operations. An atomic load followed by an atomic replacement does not make the pair an atomic update. Reproduce the behavior consumers rely on rather than the entire feature set of the external system. If a role has no meaningful purpose beyond hosting a fake, prefer the concrete object.

See [OI-064 · Semantic Fakes](../idioms/OI-064.md), [OI-001 · Behavioral Objects](../idioms/OI-001.md), [OI-002 · Behavioral Autonomy](../idioms/OI-002.md), [OI-013 · Minimal Behavioral Contracts](../idioms/OI-013.md), [OI-014 · Semantic State Evolution](../idioms/OI-014.md), and [OI-060 · No Redundant Intermediaries](../idioms/OI-060.md). The [candidate corpus](../corpus/fundamentals/semantic-fakes/README.md) demonstrates ordinary application use on the 0.9 development line. Stable 0.8.x retains test-only role fakes.
