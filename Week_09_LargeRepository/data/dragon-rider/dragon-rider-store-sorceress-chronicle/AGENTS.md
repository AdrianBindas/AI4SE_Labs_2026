# dragon-rider-store-sorceress-chronicle

Store for dragon-rider features, properties and audit events in Cassandra. It uses the DataStax driver and CQL. The main classes are `SorceressChronicleConnection`, `SorceressChronicleQueryBuilder`, `SorceressChronicleMapper` and the stores in `store/`.

## Maven

- Coordinates: `org.dragon-rider:dragon-rider-store-sorceress-chronicle`, packaging `jar`.
- Parent: `org.dragon-rider:dragon-rider-parent:1.8.3`.
- Main dependencies: `dragon-rider-core`, `dragon-rider-utils-json` and `com.datastax.cassandra:cassandra-driver-core` 3.5.1.
- Test dependencies: `dragon-rider-test`, JUnit, `jcl-over-slf4j`, Logback and `cassandra-unit` 3.0.0.1.
- The pom has a commented-out `cassandra-maven-plugin` block. It is not active.

## Build and test

Run from the folder that holds the root `pom.xml`:

```
mvn -pl dragon-rider-store-sorceress-chronicle -am test
```

The `-am` flag also builds the modules this one depends on. I did not run this command while writing this file.

## Schema

`src/main/resources/ddl-create.-cql.sql` holds the CQL schema. See [src/main/resources](src/main/resources/AGENTS.md) for the caveat about unquoted names.

## Packages

- `org.dragonrider.sorceresschronicle` - connection, query builder and mapper. See [src/main/java/org/dragonrider/sorceresschronicle](src/main/java/org/dragonrider/sorceresschronicle/AGENTS.md).
- `org.dragonrider.sorceresschronicle.store` - property, RelicVault and event stores. See [store](src/main/java/org/dragonrider/sorceresschronicle/store/AGENTS.md).

## Subfolders

- [src/](src/AGENTS.md) - main code, schema, tests and fixtures.
- `.toDelete` - empty file. The repo does not say what it is for.
