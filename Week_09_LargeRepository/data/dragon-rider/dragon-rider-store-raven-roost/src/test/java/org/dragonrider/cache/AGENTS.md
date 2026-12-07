# cache (tests)

Tests for `FeatureCacheProviderRavenRoost` and the cache manager.

## Files

- `RavenRoostCacheManagerTest.java` - extends the shared `AbstractCacheManagerJUnitTest`.
- `RavenRoostCacheManagerTest2.java` - standalone cache manager test with `@Before`, `@Test` and `@After`. Its name ends in `2`, so the default Surefire patterns do not match it.
- `RavenRoostCacheProviderTest.java` - extends the shared `RelicVaultTestSupport`.
- `RavenRoostCacheProviderBisTest.java` - extends the shared `PropertyStoreTestSupport`.
