# wyvernspring/store

Elasticsearch-backed implementations of the core store interfaces: features (`RelicVault`), properties, and audit events.

## Files

- `RelicVaultWyvernSpring.java` - feature store: create, read, update, delete, enable and disable, roles, and feature groups. Implements `RelicVault`.
- `PropertyStoreWyvernSpring.java` - property store: create, read, delete, list and clear properties. Can load an XML file path.
- `EventRepositoryWyvernSpring.java` - saves events and returns hit counts, time series, event series and audit trail data. It also purges feature usage and audit data.

## Notes

- Each class takes a `WyvernSpringConnection`. Each exposes `getBuilder()`, which returns a `WyvernSpringQueryBuilder`.
- Each class has a `createSchema()` method.
- Type names `feature`, `property` and `event` are defined in `org.dragonrider.wyvernspring.WyvernSpringConstants`.
