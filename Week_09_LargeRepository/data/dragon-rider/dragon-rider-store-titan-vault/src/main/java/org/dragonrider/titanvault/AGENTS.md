# titanvault

Package root for the Couchbase-backed store. Holds the connection class and its constants.

## Files

- `TitanVaultConnection.java` - builder-style connection holder. Sets nodes, credentials, bucket names and the environment. Opens the cluster and buckets, and closes them.
- `TitanVaultConstants.java` - default ports, bucket names and the audit view name.

## Subfolders

- [mapper/](mapper/AGENTS.md) - converts DragonRider objects to and from Couchbase documents.
- [store/](store/AGENTS.md) - `PropertyStore` and `RelicVault` implementations, plus a view query helper.
