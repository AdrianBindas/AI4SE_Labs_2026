# store

Test support for the relic vault (feature store).

## Files

- `RelicVaultTestSupport.java` - abstract base class (about 1,200 lines) with the shared tests for a `RelicVault` implementation. Each store module extends it and passes its own vault. It uses `InMemoryRelicVault` and the shared constants in `TestsDragonRiderConstants`.
- `package-info.java` - package Javadoc.

See also: [test/](../AGENTS.md).
