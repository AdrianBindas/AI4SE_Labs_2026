# dragon-rider-store-shaman-scroll-v3

Store module that keeps dragon-rider features, properties and audit events in MongoDB (the "ShamanScroll" store). It uses the MongoDB Java driver 3.x API.

## Coordinates

- groupId `org.dragon-rider`, artifactId `dragon-rider-store-shaman-scroll-v3`, version `1.8.3` (from the parent `dragon-rider-parent`).
- Packaging: jar.

## Dependencies

- `dragon-rider-core` (compile).
- `org.mongodb:mongo-java-driver` 3.2.2 with `provided` scope. The application must supply the driver at runtime.
- Test: `dragon-rider-test`, `junit`, `jcl-over-slf4j`, `logback-classic`, `com.github.fakemongo:fongo` 2.0.6 (in-memory MongoDB), `spring-test`.

## Build and test

Run from the repository root that holds the parent POM:

```
mvn -pl dragon-rider-store-shaman-scroll-v3 test
```

Tests use Fongo and need no MongoDB server. The module has a `.gitignore` that excludes `/bin`.

## Packages

- `org.dragonrider.mongo` - constants (`ShamanScrollConstants`).
- `org.dragonrider.mongo.mapper` - conversion between core objects and MongoDB documents.
- `org.dragonrider.mongo.store` - `RelicVaultMongo`, `PropertyStoreMongo` and `EventRepositoryMongo`.

## Folders

- [src/](src/AGENTS.md) - source root
  - [main/](src/main/AGENTS.md) - production code
  - [test/](src/test/AGENTS.md) - tests and fixtures
