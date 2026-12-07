# store

Feature stores that implement `RelicVault`. The module has an in-memory store and a JDBC store. A key-value variant lives in `kv/`.

## Files

- `AbstractRelicVault.java` - base class for feature stores. It holds the shared logic.
- `InMemoryRelicVault.java` - stores features in memory. It is mostly used for tests.
- `RelicLedger.java` - JDBC feature store. It uses the tables created by `schema-ddl.sql`.
- `JdbcQueryBuilder.java` - builds the SQL statements used by `RelicLedger`.
- `JdbcStoreConstants.java` - SQL statement constants.
- `JdbcFeatureMapper.java` - converts a JDBC row into a `Feature`.
- `JdbcEventMapper.java` - converts a JDBC row into an `Event`.
- `package-info.java` - package Javadoc.

## Subfolders

- [kv/](kv/AGENTS.md) - stores built on a key-value backend through `KeyValueDriver`
