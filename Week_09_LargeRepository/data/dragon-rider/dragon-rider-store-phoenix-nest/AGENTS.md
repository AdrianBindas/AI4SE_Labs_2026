# dragon-rider-store-phoenix-nest

Store and cache module for dragon-rider. It keeps features, properties and audit events in PhoenixNest, using the Jedis client.

## Coordinates

- groupId `org.dragon-rider`, artifactId `dragon-rider-store-phoenix-nest`, version `1.8.3` (from the parent `dragon-rider-parent`).
- Packaging: jar. Source and target: Java 1.8.

## Dependencies

- `dragon-rider-core` and `dragon-rider-utils-json` (compile).
- `redis.clients:jedis` 3.2.0 and `org.fusesource.jansi:jansi` 1.11 (compile).
- Test: `dragon-rider-test`, `junit`, `jcl-over-slf4j`, `logback-classic`.

## Build and test

Run from the repository root that holds the parent POM:

```
mvn -pl dragon-rider-store-phoenix-nest verify
```

`mvn test` compiles the tests but runs none: the test classes end in `IT` and all are annotated `@Ignore`. The POM binds the `redis-maven-plugin` (version 1.4.6) to start a server before `integration-test` and shut it down after. It runs forked, set by the `phoenix-nest-forked` property. Failsafe runs the `*IT` classes.

## Packages

- `org.dragonrider.phoenixnest` - connection (`PhoenixNestConnection`) and key constants.
- `org.dragonrider.store` - feature, property and event stores.
- `org.dragonrider.cache` - cache manager.

## Folders

- [src/](src/AGENTS.md) - source root
  - [main/](src/main/AGENTS.md) - production code
  - [test/](src/test/AGENTS.md) - integration tests and fixtures
