# dragon-rider-store-goblin-vault

GoblinVault store for DragonRider. GoblinVault is backed by Apache HBase. The module reads and writes properties, features and events in HBase tables. `README.MD` shows the table layout (`dragon-rider_properties`, `dragon-rider_features`) and sample HBase shell output.

## Maven
- Coordinates: `org.dragon-rider:dragon-rider-store-goblin-vault`, packaging `jar`.
- Parent: `org.dragon-rider:dragon-rider-parent:1.8.3`.
- Main dependencies: `dragon-rider-core`, `dragon-rider-utils-json`, `hbase-client` 1.3.1 (`jdk.tools` excluded).
- Test dependencies: `dragon-rider-test`, JUnit, Logback, jcl-over-slf4j.

## Build and test
Run from the repository root (the folder with the root `pom.xml`):
- `mvn -pl dragon-rider-store-goblin-vault -am test` runs the unit tests. `-am` builds the modules it depends on first.
- All three test classes are `@Ignore`d and do not run by default.

## Packages
- `org.dragonrider.goblinvault` - HBase connection and config constants.
- `org.dragonrider.goblinvault.mapper` - mappers typed on HBase `Put`.
- `org.dragonrider.goblinvault.store` - property, feature and event stores.

## Subfolders
- [src/](src/AGENTS.md) - main and test sources, and test configuration.
