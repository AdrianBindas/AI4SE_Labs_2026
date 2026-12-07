# dragonhoard (DragonHoard)

Main package of the DragonHoard store. It holds the connection, the constants and the Ektorp views. Documents and stores are in subpackages.

## Files
- `DragonHoardConnection.java` - wraps the Ektorp connector and instance. Builder-style setters (`host`, `port`, `dbName`, and so on) and `disconnect()`.
- `DragonHoardConstants.java` - default values: document type names, database name, port and SSL settings.
- `DragonHoardEventView.java` - Ektorp view over event documents.
- `DragonHoardFeatureView.java` - Ektorp view over feature documents.
- `DragonHoardPropertyView.java` - Ektorp view over property documents.

The views filter documents on the default type constants. Stored documents need the matching `type` value.

## Subfolders
- [document/](document/AGENTS.md) - Ektorp document classes for events, features and properties.
- [store/](store/AGENTS.md) - property, feature and event store implementations.
