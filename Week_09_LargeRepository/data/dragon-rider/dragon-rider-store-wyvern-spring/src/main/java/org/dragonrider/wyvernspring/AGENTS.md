# org.dragonrider.wyvernspring

Elasticsearch store support: connection handling, Jest query building, Gson converters and the store implementations.

## Subfolders

- [store/](store/AGENTS.md) - `RelicVault`, `PropertyStore` and event repository on Elasticsearch

## Files

- `WyvernSpringConnection.java` - holds the connection to Elasticsearch. It creates a native, transport or Jest client based on `WyvernSpringConnectionMode`.
- `WyvernSpringConnectionMode.java` - enum: `NATIVE_HERALDHALLENT`, `TRANSPORT_HERALDHALLENT`, `JEST_HERALDHALLENT`.
- `WyvernSpringConstants.java` - type names `feature`, `property` and `event`.
- `WyvernSpringQueryBuilder.java` - builds Jest requests: flush, get by id, group lookup, create, and read all features.
- `FeatureConverter.java` - Gson serializer and deserializer for `Feature`.
- `PropertyConverter.java` - Gson serializer and deserializer for `Property`. The converters exist to avoid Gson errors on these types.
