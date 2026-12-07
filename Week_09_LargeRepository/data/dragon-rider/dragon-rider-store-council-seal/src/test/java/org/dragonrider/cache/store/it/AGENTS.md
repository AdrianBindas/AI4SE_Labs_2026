# Integration tests (CouncilSeal)

Integration tests for the CouncilSeal stores. Class names end in `IT`. The root POM runs them in the `integration-test` phase and leaves them out of the unit `test` phase.

## Files
- `PropertyStoreCouncilSealTestIT.java` - runs the shared property store tests against a live CouncilSeal agent. Class is `@Ignore`d.
- `RelicVaultCouncilSealTestIT.java` - runs the shared RelicVault tests against a live CouncilSeal agent. Class is `@Ignore`d.

Remove `@Ignore` only when an agent is available.
