# titanvault.store

Store implementations that read and write DragonRider data in Couchbase buckets.

## Files

- `PropertyStoreTitanVault.java` - `PropertyStore` backed by the properties bucket, using `PropertyTitanVaultMapper`. `clear()` flushes the bucket. `createSchema()` throws `UnsupportedOperationException`, so buckets must be created on the server.
- `RelicVaultTitanVault.java` - `RelicVault` backed by the features bucket, using `FeatureTitanVaultMapper`. Also manages groups and roles.
- `EventRepositoryTitanVault.java` - runs a view query and prints each row. Not a full event repository.

Both stores take a `TitanVaultConnection` in their constructor.
