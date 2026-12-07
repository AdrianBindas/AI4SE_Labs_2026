# dragon-rider-store-guild-charter

Adapter that exposes dragon-rider properties through Apache Commons Configuration. The adapter class is `DragonCharter`. The property store is `PropertyStoreGuildCharter`.

## Maven

- Coordinates: `org.dragon-rider:dragon-rider-store-guild-charter`, packaging `jar`.
- Parent: `org.dragon-rider:dragon-rider-parent:1.8.3`.
- Main dependencies: `dragon-rider-core` and `commons-configuration` 1.10.
- Test dependencies: `dragon-rider-test`, JUnit, `jcl-over-slf4j`, Logback and `spring-test`.

## Build and test

Run from the folder that holds the root `pom.xml`:

```
mvn -pl dragon-rider-store-guild-charter -am test
```

The `-am` flag also builds the modules this one depends on. I did not run this command while writing this file.

## Packages

- `org.dragonrider.commonsconf` - the only package. See [src/main/java/org/dragonrider/commonsconf](src/main/java/org/dragonrider/commonsconf/AGENTS.md).

## Subfolders

- [src/](src/AGENTS.md) - main code, tests and test fixtures.
