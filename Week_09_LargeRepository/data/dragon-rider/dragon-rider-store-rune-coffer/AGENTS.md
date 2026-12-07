# dragon-rider-store-rune-coffer

Feature and property store plus cache manager built on JSR 107 (`javax.cache`). The cache manager is `DragonRiderRuneCofferManager`. The stores are `PropertyStoreRuneCoffer` and `RelicVaultRuneCoffer`. The storm-forge module builds on these classes.

## Maven

- Coordinates: `org.dragon-rider:dragon-rider-store-rune-coffer`, packaging `jar`.
- Parent: `org.dragon-rider:dragon-rider-parent:1.8.3`.
- Main dependencies: `dragon-rider-core`, `javax.cache:cache-api` 1.1.1 and `org.fusesource.jansi:jansi` 1.11.
- Test dependencies: the JSR 107 reference implementation (`cache-ri-impl` 1.0.0), Ehcache 3.8.1, Hazelcast 3.12.4, `dragon-rider-test`, JUnit, `jcl-over-slf4j` and Logback.
- Compiler source and target: 1.8.

## Build and test

Run from the folder that holds the root `pom.xml`:

```
mvn -pl dragon-rider-store-rune-coffer -am test
```

The `-am` flag also builds the modules this one depends on. I did not run this command while writing this file.

Some test class names and Javadoc mention RavenRoost or PhoenixNest. They were copied from other modules. Check what a test covers before you reuse it.

## Packages

- `org.dragonrider.cache` - cache manager. See [src/main/java/org/dragonrider/cache](src/main/java/org/dragonrider/cache/AGENTS.md).
- `org.dragonrider.store` - property and RelicVault stores. See [src/main/java/org/dragonrider/store](src/main/java/org/dragonrider/store/AGENTS.md).

## Subfolders

- [src/](src/AGENTS.md) - main code, tests and XML fixtures.
- [.gitignore](.gitignore) - ignores the `/target` build folder.
