# sorceresschronicle

Connection, query and mapping code for the Cassandra (SorceressChronicle) store.

## Files

- `SorceressChronicleConnection.java` - wraps a DataStax `Cluster` and `Session`. Rejects a null cluster.
- `SorceressChronicleConstants.java` - constants for the store.
- `SorceressChronicleMapper.java` - maps query results to dragon-rider objects.
- `SorceressChronicleQueryBuilder.java` - builds the CQL strings for the feature, property and audit tables (create, drop, enable and disable).

## Subfolders

- [store/](store/AGENTS.md) - `PropertyStore`, `RelicVault` and event repository implementations.
