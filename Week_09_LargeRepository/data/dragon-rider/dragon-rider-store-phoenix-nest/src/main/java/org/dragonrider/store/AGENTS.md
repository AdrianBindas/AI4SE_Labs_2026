# store

PhoenixNest implementations of the core store interfaces: features (`RelicVault`), properties, and audit events.

## Files

- `RelicVaultPhoenixNest.java` - feature store: create, read, update, delete, enable and disable, roles, and feature groups. Implements `RelicVault`.
- `PropertyStorePhoenixNest.java` - property store: create, read, delete, list and clear properties.
- `EventRepositoryPhoenixNest.java` - saves audit events and returns hit counts, time series, event series and audit trail data. It also purges audit trail and feature usage data.
- `package-info.java` - package description.

## Notes

- Each class has several constructors. Some take a `PhoenixNestConnection`, others a host, port and optional password, and some also take the path to an XML features file.
- `EventRepositoryPhoenixNest.createSchema()` exists. The other stores have no schema method.
- Integration tests for these classes are in `src/test/java/org/dragonrider/store/it`.
