# store

JDBC implementations of the three DragonRider store interfaces. Each class has a no-argument constructor and a constructor that takes a `DataSource`.

## Files

- `TreasuryLedger.java` - feature store (`RelicVault`). Creates, reads, enables and disables features. `@Repository`.
- `CustodyLedger.java` - property store (`PropertyStore`). `@Repository`.
- `AuditLedger.java` - event repository (`EventRepository`). Includes hit-count queries that use `HitCountRowMapper`.
- `package-info.java` - package Javadoc. It describes the package as a RelicVault implementation only, although the package also holds the property and event stores.

## Subfolders

- [dto/](dto/AGENTS.md) - `HitCountDto`, the result type for hit-count queries
- [rowmapper/](rowmapper/AGENTS.md) - Spring `RowMapper` classes for features, properties, events, roles and hit counts

## Conventions

- Stores throw `IllegalStateException` when used without a data source.
- `createSchema()` creates the tables. The test resources show the expected table layout.
