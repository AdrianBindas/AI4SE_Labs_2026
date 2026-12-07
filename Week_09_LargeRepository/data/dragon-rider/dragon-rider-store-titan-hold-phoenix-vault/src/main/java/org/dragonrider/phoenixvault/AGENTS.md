# phoenixvault

Shared code for the DynamoDB stores: the base client, constants and table settings. The `feature` and `property` subfolders hold the two store implementations.

## Files

- `PhoenixVaultClient.java` - abstract base class for the DynamoDB clients. It opens the table and provides item lookup and deletion. Subclasses supply the key, the mapping, the table creation and the not-found exception.
- `PhoenixVaultConstants.java` - interface with the table names, the `dragonrider.store.phoenixvault.*` configuration keys, the default capacity (5 read, 5 write) and the attribute names used in DynamoDB items.

## Subfolders

- [feature/](feature/AGENTS.md) - feature store (`RelicVault`) on DynamoDB
- [property/](property/AGENTS.md) - property store on DynamoDB
