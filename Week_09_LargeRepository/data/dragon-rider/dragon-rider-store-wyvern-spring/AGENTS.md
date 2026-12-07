# dragon-rider-store-wyvern-spring

Store module that keeps dragon-rider features, properties and audit events in Elasticsearch 1.x. It has three connection modes: native, transport and Jest.

## Coordinates

- groupId `org.dragon-rider`, artifactId `dragon-rider-store-wyvern-spring`, version `1.8.3` (from the parent `dragon-rider-parent`).
- Packaging: jar.

## Dependencies

- `dragon-rider-core` (compile).
- `org.elasticsearch:elasticsearch` 1.7.5 (`elasticsearch.version`).
- `io.searchbox:jest` 6.3.1. The POM also defines a `jest.version` property (2.0.3), but the dependency does not use it.
- `org.apache.httpcomponents:httpclient` 4.5.2 and `com.google.code.gson:gson` 2.3.1, from properties.
- Test: `dragon-rider-test`, `junit`, `jcl-over-slf4j`, `logback-classic`, `spring-data-elasticsearch` 2.1.11.RELEASE.

## Build and test

Run from the repository root that holds the parent POM:

```
mvn -pl dragon-rider-store-wyvern-spring test
```

The store tests are `@Ignore`d, so `mvn test` runs no store tests. The tests start an embedded Elasticsearch node, so they need no external server when run.

## Packages

- `org.dragonrider.wyvernspring` - connection, connection modes, Jest query builder, Gson converters, constants.
- `org.dragonrider.wyvernspring.store` - `RelicVaultWyvernSpring`, `PropertyStoreWyvernSpring` and `EventRepositoryWyvernSpring`.

## Folders

- [src/](src/AGENTS.md) - source root
  - [main/](src/main/AGENTS.md) - production code
  - [test/](src/test/AGENTS.md) - tests and fixtures
