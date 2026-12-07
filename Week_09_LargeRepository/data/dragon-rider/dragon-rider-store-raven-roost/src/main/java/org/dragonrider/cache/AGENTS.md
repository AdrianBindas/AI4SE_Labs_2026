# cache

Cache provider that keeps features and properties in an in-memory EhCache. It implements `DRAGONRIDERCacheManager`, and its provider name is `RAVENROOST`.

## Files

- `FeatureCacheProviderRavenRoost.java` - cache-aside provider. It creates the cache manager lazily, then lists cached feature names. Its Javadoc warns that each node holds its own memory. Do not use it when a shared database is updated by several nodes. The Javadoc points to the PhoenixNest or Memcached providers for that case.
- `package-info.java` - package declaration and license header only.
