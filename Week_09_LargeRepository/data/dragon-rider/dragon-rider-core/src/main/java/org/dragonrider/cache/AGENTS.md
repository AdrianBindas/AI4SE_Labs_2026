# cache

Caching layer placed in front of `RelicVault` and `PropertyStore` to reduce reads from external storage.

## Files

- `DRAGONRIDERCacheManager.java` - interface for cache implementations.
- `InMemoryCacheManager.java` - in-memory cache. It must not be used with an external store shared by several nodes, because each node keeps its own copy.
- `InMemoryCacheEntry.java` - cached value with its insertion date.
- `DragonRiderCacheProxy.java` - proxy that reads through the cache and implements `RelicVault` and `PropertyStore`.
- `Store2CachePollingScheduler.java` - schedules polling of the stores on a fixed delay.
- `Store2CachePollingWorker.java` - reads values from a store and copies them into the cache. It runs in the scheduler.
- `package-info.java` - package Javadoc.
