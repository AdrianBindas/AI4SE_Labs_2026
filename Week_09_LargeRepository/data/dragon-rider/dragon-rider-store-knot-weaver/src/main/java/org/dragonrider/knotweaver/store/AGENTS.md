# store

Neo4j-backed implementations of the core `RelicVault` and `PropertyStore` interfaces.

## Files

- `RelicVaultKnotWeaver.java` - feature store: create, read, update, delete, enable/disable, roles, and feature groups. Extends `AbstractRelicVault`.
- `PropertyStoreKnotWeaver.java` - property store: create, read, update, delete, and list properties. Extends `AbstractPropertyStore`.
- `package-info.java` - package description.

## Notes

- Both classes take a Neo4j `GraphDatabaseService`. Use the constructor that takes one, or call `setGraphDb`.
- `createSchema()` creates the database schema. `RelicVaultKnotWeaverSchemaTest` covers it.
- Queries are built from the constants in `org.dragonrider.knotweaver.DragonRiderKnotWeaverConstants`.
- Nodes are turned into `Feature` objects by `org.dragonrider.knotweaver.mapper.KnotWeaverMapper`.
