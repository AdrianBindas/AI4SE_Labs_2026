# store

Tests for the in-memory stores and the shared store test base classes.

## Files

- `AbstractCacheManagerTest.java` - coverage tests for the cache manager base class.
- `InMemoryEventStoreTest.java` - runs `EventRepositoryTestSupport` against the in-memory event store.
- `InMemoryFeatureCache.java` - runs `AbstractCacheManagerJUnitTest` against the in-memory cache.
- `InMemoryPropertyStoreTest.java` - runs `PropertyStoreTestSupport` against the in-memory property store.
- `InMemoryRelicVaultTest.java` - runs `RelicVaultTestSupport` against `InMemoryRelicVault`.
- `MockPropertyStore.java` - mock `PropertyStore` used by the tests.
- `MockRelicVault.java` - mock `RelicVault` used by the tests.

See also: [test/](../AGENTS.md).
