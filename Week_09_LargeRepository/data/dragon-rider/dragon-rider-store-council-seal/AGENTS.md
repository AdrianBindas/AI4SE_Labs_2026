# dragon-rider-store-council-seal

CouncilSeal store for DragonRider. In this module, CouncilSeal means Consul. The code talks to Consul through the `consul-client` library. It stores properties and features as keys in Consul's key-value store, and builds audit keys for hits, misses and the audit trail.

## Maven
- Coordinates: `org.dragon-rider:dragon-rider-store-council-seal`, packaging `jar`.
- Parent: `org.dragon-rider:dragon-rider-parent:1.8.3`.
- Main dependencies: `dragon-rider-core`, `dragon-rider-utils-json`, `consul-client` 0.14.0, Jackson 2.10.0 (annotations, core, databind, Guava datatype), jansi 1.11.
- Test dependencies: `dragon-rider-test`, JUnit, `embedded-consul` 0.3.1, Logback, jcl-over-slf4j.

## Build and test
Run from the repository root (the folder with the root `pom.xml`):
- `mvn -pl dragon-rider-store-council-seal -am test` runs the unit tests. `-am` builds the modules it depends on first.
- `mvn -pl dragon-rider-store-council-seal -am verify` also runs the `*IT` classes in the `integration-test` phase.
- All four test classes are `@Ignore`d and do not run by default. The integration tests need a live Consul agent.

Some test Javadoc names PhoenixNest. The code uses Consul.

## Packages
- `org.dragonrider.councilseal` - Consul connection and key constants.
- `org.dragonrider.councilseal.store` - property store and RelicVault.
- Tests use `org.dragonrider.cache.store` and `org.dragonrider.cache.store.it`.

## Subfolders
- [src/](src/AGENTS.md) - main and test sources, and test configuration.
