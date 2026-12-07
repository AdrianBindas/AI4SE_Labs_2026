# dragon-rider-store-willow-ledger

Relational store for DragonRider. It keeps features, properties and events in a SQL database, using Spring JDBC. The three stores are `TreasuryLedger` (feature store), `CustodyLedger` (property store) and `AuditLedger` (event repository).

## Maven

- Artifact: `org.dragon-rider:dragon-rider-store-willow-ledger` (jar)
- Parent: `org.dragon-rider:dragon-rider-parent:1.8.3`
- Main dependencies: `dragon-rider-core`, `spring-jdbc`, `spring-context`
- Test dependencies: `dragon-rider-test`, `junit`, `spring-test`, `hsqldb`, `logback-classic`, `jcl-over-slf4j`

## Build and test

Run from the `dragon-rider` root folder:

    mvn -pl dragon-rider-store-willow-ledger test

The parent pom runs unit tests in the `test` phase. Classes named `*IT` run in the `integration-test` phase. This module has none.

## Packages

- `org.dragonrider.willowledger.store` - the three stores. See [store/](src/main/java/org/dragonrider/willowledger/store/AGENTS.md).
- `org.dragonrider.willowledger.store.rowmapper` - JDBC row mappers for features, properties, events, roles and hit counts.
- `org.dragonrider.willowledger.store.dto` - `HitCountDto`.
- `org.dragonrider.test.store` - tests for the stores. See [test/store/](src/test/java/org/dragonrider/test/store/AGENTS.md).

## Subfolders

- [src/](src/AGENTS.md) - main sources, tests and test resources
