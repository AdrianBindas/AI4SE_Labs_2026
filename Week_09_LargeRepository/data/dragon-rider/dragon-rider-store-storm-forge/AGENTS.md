# dragon-rider-store-storm-forge

StormForge variant of the rune-coffer store. The cache manager is `CacheManagerStormForge`. The stores are `PropertyStoreStormForge` and `RelicVaultStormForge`. Each store extends its rune-coffer counterpart.

## Maven

- Coordinates: `org.dragon-rider:dragon-rider-store-storm-forge`, packaging `jar`.
- Parent: `org.dragon-rider:dragon-rider-parent:1.8.3`.
- Main dependencies: `dragon-rider-store-rune-coffer` (same version as this module), `com.hazelcast:hazelcast` 3.5.3 and `org.fusesource.jansi:jansi` 1.11.
- Test dependencies: `dragon-rider-test`, JUnit, `jcl-over-slf4j` and Logback.
- Compiler source and target: 1.8.
- The `jsr107.version` property is declared but no dependency uses it.

## Build and test

Run from the folder that holds the root `pom.xml`:

```
mvn -pl dragon-rider-store-storm-forge -am test
```

The `-am` flag also builds the rune-coffer module. I did not run this command while writing this file.

The storm-forge config fixture contains password elements. Do not copy its values.

## Packages

- `org.dragonrider.stormforge` - cache manager. See [stormforge](src/main/java/org/dragonrider/stormforge/AGENTS.md).
- `org.dragonrider.stormforge.store` - property store and RelicVault. See [store](src/main/java/org/dragonrider/stormforge/store/AGENTS.md).

## Subfolders

- [src/](src/AGENTS.md) - main code, tests and test configuration.
