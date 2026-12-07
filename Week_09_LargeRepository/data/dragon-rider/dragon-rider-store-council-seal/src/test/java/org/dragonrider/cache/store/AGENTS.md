# store tests (CouncilSeal)

Tests for the CouncilSeal property and RelicVault stores. Both start an embedded Consul process in a `@BeforeClass` method (embedded-consul library). Both classes are `@Ignore`d.

Some Javadoc in these files names another store (PhoenixNest). The code uses Consul.

## Files
- `PropertyStoreCouncilSealEmbeddedTest.java` - property store tests.
- `RelicVaultCouncilSealEmbeddedTest.java` - RelicVault (feature store) tests.

## Subfolders
- [it/](it/AGENTS.md) - integration tests that need a live CouncilSeal agent.
