# dragon-rider-store-dragon-hoard

DragonHoard store for DragonRider. It keeps properties, features and audit events as JSON documents, using the Ektorp client library. Some Javadoc names other backends (Mongo, REST). The code uses Ektorp.

## Maven
- Coordinates: `org.dragon-rider:dragon-rider-store-dragon-hoard`, packaging `jar`.
- Parent: `org.dragon-rider:dragon-rider-parent:1.8.3`.
- Main dependencies: `dragon-rider-core`, `dragon-rider-utils-json`, Ektorp 1.5.0 (`org.ektorp`, `org.ektorp.spring`), LightCouch 0.2.0, Lombok 1.18.10, commons-codec 1.13.
- Test dependencies: `dragon-rider-test`, Spring Test, JUnit, Mockito, Testcontainers 1.11.2.

## Build and test
Run from the repository root (the folder with the root `pom.xml`):
- `mvn -pl dragon-rider-store-dragon-hoard -am test` runs the unit tests. `-am` builds the modules it depends on first.
- The store tests start a `dragonhoard:latest` container with Testcontainers. Docker must be running.
- Property store tests and most event store tests are `@Ignore`d.

## Packages
- `org.dragonrider.dragonhoard` - connection, constants and Ektorp views.
- `org.dragonrider.dragonhoard.document` - document classes.
- `org.dragonrider.dragonhoard.store` - property, feature (RelicVault) and event stores.

## Subfolders
- [src/](src/AGENTS.md) - main and test sources, and test configuration.
