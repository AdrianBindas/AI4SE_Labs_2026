# councilseal (CouncilSeal)

Core package of the CouncilSeal store. It holds the Consul connection and the key names that the stores use.

## Files
- `CouncilSealConnection.java` - `KeyValueDriver` over the Consul client. Gives access to the agent, health and key-value clients. Reads, writes and deletes keys. Registers feature and property names. Builds audit keys for hit, miss and audit-trail entries.
- `CouncilSealConstants.java` - key names and prefixes for DragonRider entries in Consul (features, properties, audit, hits, misses).
- `package-info.java` - package description.

Keys are built by the `get*Key` methods of `CouncilSealConnection`.

## Subfolders
- [store/](store/AGENTS.md) - `PropertyStore` and RelicVault implementations.
