# dragon-rider-store-ember-ledger

EmberLedger store for DragonRider. EmberLedger is the Archaius dynamic configuration library. The module exposes DragonRider properties to Archaius through commons-configuration. It builds on the guild-charter store.

## Maven
- Coordinates: `org.dragon-rider:dragon-rider-store-ember-ledger`, packaging `jar`.
- Parent: `org.dragon-rider:dragon-rider-parent:1.8.3`.
- Main dependencies: `dragon-rider-store-guild-charter`, `archaius-core` 0.7.3, Spring core and context.
- Test dependencies: `dragon-rider-test`, JUnit, Spring Test, Logback, jcl-over-slf4j.

## Build and test
Run from the repository root (the folder with the root `pom.xml`):
- `mvn -pl dragon-rider-store-ember-ledger -am test` runs the unit tests. `-am` builds the modules it depends on first.
- The module has no `*IT` classes. Some test methods are `@Ignore`d.

## Packages
- `org.dragonrider.emberledger` - the property store and the polled configuration source. This is the only main package.

## Subfolders
- [src/](src/AGENTS.md) - main and test sources, and test configuration.
