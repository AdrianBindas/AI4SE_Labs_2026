# dragon-rider-utils-json

JSON conversion for DragonRider features, properties and events, built on Jackson. It also has mapper classes that store these objects as JSON strings.

## Maven

- Coordinates: `org.dragon-rider:dragon-rider-utils-json:1.8.3` (version inherited from the parent), packaging `jar`.
- Parent: `dragon-rider-parent` 1.8.3, from the repository root `pom.xml`.

## Dependencies

- Compile: `dragon-rider-core`, `jackson-databind`.
- Test: `dragon-rider-test` (`hamcrest-core` excluded), `junit`.

## Build and test

Run from the repository root (`data/dragon-rider`):

    mvn -pl dragon-rider-utils-json test

Add `-am` to also build the modules this one depends on. The tests need no external services.

## Packages

- `org.dragonrider.utils.json` - Jackson parsers for features, properties and events, and an `ObjectMapper` factory.
- `org.dragonrider.utils.mapping` - mappers from core objects to JSON strings.

## Subfolders

- [src/](src/AGENTS.md) - main sources and tests.

## Notes

- `dragon-rider-store-titan-vault` depends on this module.
- Some test resource names do not match the names used in the tests. See [src/test/resources/](src/test/resources/AGENTS.md).
