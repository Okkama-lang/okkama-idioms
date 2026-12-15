# Corpus

The first proposed group is [OI-001: Behavioral Objects](fundamentals/behavioral-objects/README.md). The second is [OI-002: Behavioral Autonomy](fundamentals/behavioral-autonomy/README.md). The third is [OI-003: Valid by Construction](fundamentals/valid-by-construction/README.md). The fourth is [OI-004: Semantic Constructors](fundamentals/semantic-constructors/README.md). [OI-007: Deferred Computation and Memoization](fundamentals/deferred-computation-and-memoization/README.md) adds candidate examples for computation strategy. [OI-009: Minimal Representation Contracts](fundamentals/minimal-representation-contracts/README.md) adds candidate examples for caps and behavioral ownership. [OI-013: Minimal Behavioral Contracts](fundamentals/minimal-behavioral-contracts/README.md) adds candidate examples for role narrowing and behavioral boundaries. [OI-014: Semantic State Evolution](fundamentals/semantic-state-evolution/README.md) adds candidate examples on meaningful immutable transitions and their limits. [OI-028: Semantic Alternatives](fundamentals/semantic-alternatives/README.md) adds candidate examples on choosing between data alternatives, behavioral objects and roles. [OI-060: No Redundant Intermediaries](fundamentals/no-redundant-intermediaries/README.md) adds contrasts between redundant forwarding and independently justified composition. [OI-029: Semantic Absence](fundamentals/semantic-absence/README.md) distinguishes legitimate absence, update intent, acquisition failure, and domain policy. None is the canonical pilot. Future groups: fundamentals, domain models, components, refactoring and applications. The pilot targets verified 0.8. Separate functional alternatives from compiler-rejection specimens. See the [validation gate](../validation/README.md).

[OI-064: Semantic Fakes](fundamentals/semantic-fakes/README.md) adds candidates for behavioral development before infrastructure selection. Its ordinary-mode examples require the 0.9 development line; they do not extend the stable 0.8 pilot or its canonical gate.

[OI-065: Semantic Collaboration](fundamentals/semantic-collaboration/README.md) adds sixteen proposed cases on composing behavior without appropriating collaborator responsibilities. Its ordinary-mode fakes require the 0.9 development line.

[OI-055: Semantic Effect Boundaries](fundamentals/semantic-effect-boundaries/README.md) adds nine candidate cases on resource identity, consistency, snapshots, time, and observable effects. Replay uses a pinned development build; the canonical gate is unchanged.

[OI-036: Semantic Failure](fundamentals/semantic-failure/README.md) adds fifteen candidate examples on fail-fast contracts, typed errors, uncertainty and invariant containment. Its pinned development replay does not change the canonical gate.

[OI-038: Failure Boundaries](fundamentals/failure-boundaries/README.md) adds twelve proposed cases on propagation, meaningful translation, cleanup, recovery, and termination. Its pinned development replay does not change the canonical gate.

[OI-033: Semantic Equality](fundamentals/semantic-equality/README.md) adds fourteen candidate cases separating structural equality, domain/resource identity, specific equivalence and ordering. Its pinned development replay does not change the canonical gate.

[OI-061: Behavioral Testing](fundamentals/behavioral-testing/README.md) proposes ten candidate cases using native unit tests of public behavior. Its pinned development replay does not change the canonical gate.

See [post-audit verification](POST-AUDIT.md) for the consolidated candidate replay and independent review evidence.

[PROP-0001 / OI-066: Cross Representation Boundaries Early](fundamentals/representation-boundaries/README.md) proposes eight candidates on explicit conversion, ownership and typed caps. Its candidate replay does not change the canonical gate.
