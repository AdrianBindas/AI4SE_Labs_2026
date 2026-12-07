# cache

Cache manager for dragon-rider features and properties, built on JSR 107 (`javax.cache`).

## Files

- `DragonRiderRuneCofferManager.java` - creates the JSR 107 caches `dragonriderFeatures` and `dragonriderProperties`. Gets the caching provider from a provider instance or a class name. Offers get, put, evict and clear methods for both caches. Implements `DRAGONRIDERCacheManager`.
- `package-info.java` - package Javadoc.

## Notes

- Subclasses can change cache configuration through the protected `get...CacheConfiguration` and `create...` methods.
- `CacheManagerStormForge` in the storm-forge module extends this class.
