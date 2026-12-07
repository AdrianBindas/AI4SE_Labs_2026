# dragon-rider-store-ember-forge

EmberForge store for DragonRider. EmberForge is built on Apache Ignite (`ignite-core`). The module reuses the RuneCoffer store base from `dragon-rider-store-rune-coffer`. It adds a JSR 107 (`javax.cache`) caching provider and cache manager for EmberForge.

## Maven
- Coordinates: `org.dragon-rider:dragon-rider-store-ember-forge`, packaging `jar`.
- Parent: `org.dragon-rider:dragon-rider-parent:1.8.3`.
- Main dependencies: `dragon-rider-store-rune-coffer`, `ignite-core` (version 2.7.5, managed in the root `pom.xml`), jansi 1.11.
- Test dependencies: `dragon-rider-test`, JUnit, Logback, jcl-over-slf4j.
- The POM declares `jsr107.version` and `ember-forge.version` properties. Nothing in this POM uses them.

## Build and test
Run from the repository root (the folder with the root `pom.xml`):
- `mvn -pl dragon-rider-store-ember-forge -am test` runs the unit tests. `-am` builds the modules it depends on first.
- `CacheManagerEmberForgeTest` has Javadoc saying it needs a grid. Check that before running it.

## Packages
- `org.dragonrider.emberforge` - cache manager that extends the RuneCoffer manager.
- `org.dragonrider.emberforge.runecoffer` - JSR 107 provider and cache manager.
- `org.dragonrider.emberforge.store` - property store and RelicVault for EmberForge.

## Subfolders
- [src/](src/AGENTS.md) - main and test sources, and test configuration.
