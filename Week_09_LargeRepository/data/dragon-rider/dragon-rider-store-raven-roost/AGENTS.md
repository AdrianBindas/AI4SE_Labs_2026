# dragon-rider-store-raven-roost

Store and cache provider for DragonRider that keeps features and properties in EhCache. It is named "RavenRoost" in the code. It provides `RelicVaultRavenRoost` (feature store), `PropertyStoreRavenRoost` (property store), `EventRepositoryRavenRoost` (event repository, mostly stubs) and `FeatureCacheProviderRavenRoost` (cache provider).

The cache is local to each JVM. The Javadoc of `FeatureCacheProviderRavenRoost` warns against using it when several nodes share a database.

## Maven

- Artifact: `org.dragon-rider:dragon-rider-store-raven-roost` (jar)
- Parent: `org.dragon-rider:dragon-rider-parent:1.8.3`
- Main dependencies: `dragon-rider-core`, `dragon-rider-utils-json`, `ehcache` 2.10.6
- Test dependencies: `dragon-rider-test`, `junit`, `jcl-over-slf4j`, `logback-classic`, and the Terracotta toolkit jars (`terracotta-toolkit-runtime` 4.3.1, `terracotta-toolkit-api` 2.7, `terracotta-toolkit-api-internal` 1.17)
- Build plugins: `properties-maven-plugin` sets `tc.config` before integration tests. The `maven-failsafe-plugin` runs integration tests. A `tc-maven-plugin` block is commented out.
- Declares two Terracotta Maven repositories (snapshots and releases).

## Build and test

Run from the `dragon-rider` root folder:

    mvn -pl dragon-rider-store-raven-roost test

Unit tests run in the `test` phase. The `*IT` class runs in `integration-test` and is `@Ignore`d. `RavenRoostCacheManagerTest2` does not match the default Surefire name patterns, so it does not run in the standard test phase.

## Packages

- `org.dragonrider.cache` - `FeatureCacheProviderRavenRoost`. See [cache/](src/main/java/org/dragonrider/cache/AGENTS.md).
- `org.dragonrider.ravenroost` - cache names, default lifetimes and `DragonRiderRavenRoostWrapper`. See [ravenroost/](src/main/java/org/dragonrider/ravenroost/AGENTS.md).
- `org.dragonrider.store` - the three stores. See [store/](src/main/java/org/dragonrider/store/AGENTS.md).

## Subfolders

- [src/](src/AGENTS.md) - main code, tests and test resources
