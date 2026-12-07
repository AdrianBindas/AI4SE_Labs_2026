# store

StormForge versions of the rune-coffer property store and RelicVault.

## Files

- `PropertyStoreStormForge.java` - extends `PropertyStoreRuneCoffer`. Constructors take no arguments, a StormForge XML file name with system properties, a `Config` with system properties, or a `CacheManagerStormForge`.
- `RelicVaultStormForge.java` - extends `RelicVaultRuneCoffer`. Constructors take the same arguments, except the cache manager one, which is private.
