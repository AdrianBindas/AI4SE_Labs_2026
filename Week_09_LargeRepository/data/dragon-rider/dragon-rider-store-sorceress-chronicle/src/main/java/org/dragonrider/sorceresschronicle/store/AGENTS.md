# store

Property, feature and event stores that use Cassandra through `SorceressChronicleConnection`.

## Files

- `PropertyStoreSorceressChronicle.java` - `PropertyStore` extending `AbstractPropertyStore`.
- `RelicVaultSorceressChronicle.java` - `RelicVault` implementation for the Cassandra store. Its Javadoc holds general Cassandra data-modelling notes.
- `EventRepositorySorceressChronicle.java` - `EventRepository` for audit events. Its Javadoc says audit is not implemented yet. Check the methods before relying on it.

## Notes

- `EventRepositorySorceressChronicle` holds a `SorceressChronicleConnection` and exposes it through `getConnection` and `setConn`.
