# Questions for the language author

M1 discussion material only. None of these questions implies a preferred answer.

1. When does a successor describe an enduring object's evolution better than an ADT describing mutually exclusive states? Which examples should test both?
2. Where does a role protect a real module boundary, and when does it merely duplicate a single implementation’s shape?
3. When does a cap provide a stable interpretation rather than an accessor under a different name? What change should leave clients untouched?
4. Which invariants should hold from construction onward, and how should reconstruction from persistence deal with historical or invalid data?
5. Which domain concepts need identity, structural equality, or neither? What should remain explicit to the caller?
6. When is simple data plus functions clearer than behavioural objects? What evidence would tell us a decomposition went too far?
7. Which failures belong in a domain ADT, and which belong at an external effect boundary? How should cancellation and cleanup appear in the design?
8. How should immutable state updates interact with collections, external transactions and concurrent reads? What should the model say about limits?
9. What is the smallest maintainable boundary between a use case, storage and an integration? Which boundary should not become a rule?
10. What should distinguish a local idiom from a rule that applies broadly, and what counterexample should force an exception or rejection?
