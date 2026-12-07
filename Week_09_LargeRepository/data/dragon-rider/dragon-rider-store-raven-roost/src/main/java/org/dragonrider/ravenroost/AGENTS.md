# ravenroost

Shared setup for the RavenRoost (EhCache) stores: cache names, default lifetimes and the cache manager.

## Files

- `DRAGONRIDERRavenRoostConstants.java` - cache names (`dragonriderCacheFeatures`, `dragonriderCacheProperties`) and default time-to-live and time-to-idle, both 120. Utility class with a private constructor.
- `DragonRiderRavenRoostWrapper.java` - final class that creates the EhCache `CacheManager` once and exposes the feature and property caches. It accepts an EhCache `Configuration`, a classpath XML file name, or nothing. With nothing, it calls `CacheManager.create()`, which uses the EhCache default lookup.
- `package-info.java` - package declaration and license header only.
