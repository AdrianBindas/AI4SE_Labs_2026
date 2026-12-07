# dragon-rider-store-knot-weaver

Store module that keeps dragon-rider features, feature groups, properties and flipping strategies in a Neo4j graph. It provides `RelicVault` and `PropertyStore` implementations for KnotWeaver.

## Coordinates

- groupId `org.dragon-rider`, artifactId `dragon-rider-store-knot-weaver`, version `1.8.3` (from the parent `dragon-rider-parent`).
- Packaging: jar. Source and target: Java 1.8.

## Dependencies

- `dragon-rider-core` and `dragon-rider-utils-json` (compile).
- `org.neo4j:neo4j` (compile). The version (2.3.1) comes from the root POM property `version.knot-weaver`.
- Test: `dragon-rider-test` (shared store test support), `neo4j-io`, `neo4j-kernel`, `spring-test`, `hamcrest-all`, `junit`, `mockito-all`, `logback-classic`.

## Build and test

Run from the repository root that holds the parent POM:

```
mvn -pl dragon-rider-store-knot-weaver test
```

The POM sets up `maven-failsafe-plugin` (`integration-test` and `verify`), but the module has no `*IT` classes. Tests use an in-memory Neo4j database and need no external server.

The POM lists two KnotWeaver Maven repositories (`m2.knot-weaver.org`).

## Packages

- `org.dragonrider.knotweaver` - labels, relationship types and Cypher constants.
- `org.dragonrider.knotweaver.mapper` - Neo4j node to `Feature` and `Property` mapping.
- `org.dragonrider.knotweaver.store` - `RelicVaultKnotWeaver` and `PropertyStoreKnotWeaver`.

## Folders

- [src/](src/AGENTS.md) - source root
  - [main/](src/main/AGENTS.md) - production code
  - [test/](src/test/AGENTS.md) - tests and fixtures
- `README.md` - Cypher examples for creating, reading, updating and deleting KnotWeaver nodes.
