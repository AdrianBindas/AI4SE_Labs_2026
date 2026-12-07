# goblinvault (GoblinVault)

Main package of the GoblinVault store. It holds the HBase connection and the config constants. Mappers and stores are in subpackages.

## Files
- `GoblinVaultConnection.java` - HBase connection. Builds the HBase configuration from an XML file, a ZooKeeper quorum and port, or a `Configuration` object. Checks the configuration and creates, truncates and lists tables.
- `GoblinVaultConstants.java` - config keys and defaults for the `goblinvault.` settings (ZooKeeper quorum and port, master and region server ports).

## Subfolders
- [mapper/](mapper/AGENTS.md) - maps events, features and properties to HBase `Put` objects.
- [store/](store/AGENTS.md) - property, feature and event store implementations.
