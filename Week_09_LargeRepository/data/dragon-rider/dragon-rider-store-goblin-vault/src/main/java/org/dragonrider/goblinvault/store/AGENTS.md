# store (GoblinVault)

Store implementations for HBase. They use `GoblinVaultConnection` and the mappers in `mapper/`.

## Files
- `PropertyStoreGoblinVault.java` - property store. Extends `AbstractPropertyStore`.
- `RelicVaultGoblinVault.java` - feature store (RelicVault). Extends `AbstractRelicVault`.
- `EventRepositoryGoblinVault.java` - audit event repository. Extends `AbstractEventRepository`. Also provides time-series charts.
