# Store tests (DragonHoard)

Tests for the DragonHoard property, feature and event stores. Each class starts a `dragonhoard:latest` container with Testcontainers (`@ClassRule`), so Docker must be available.

## Files
- `PropertyStoreDragonHoardTest.java` - property store tests. Class is `@Ignore`d.
- `RelicVaultDragonHoardTest.java` - feature store (RelicVault) tests.
- `EventStoreDragonHoardTest.java` - event store tests. Most test methods are `@Ignore`d.
