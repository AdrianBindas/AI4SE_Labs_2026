# stormforge

StormForge cache manager. Builds the caching provider from a StormForge configuration.

## Files

- `CacheManagerStormForge.java` - extends `DragonRiderRuneCofferManager`. Constructors take nothing, an XML file name with system properties, or a `Config` with system properties. Overrides `initCachingProvider`. Exposes get and set for the config.

## Subfolders

- [store/](store/AGENTS.md) - StormForge property store and RelicVault.
