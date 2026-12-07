# mongo/mapper

Converts core model objects (`Feature`, `Property`, `Event`) to and from MongoDB documents.

## Files

- `MongoFeatureMapper.java` - `Feature` to `Document` and back. Uses `FeatureDocumentBuilder` for the write side.
- `MongoPropertyMapper.java` - `Property` to `Document` and back. It also has a `fromStore` overload that reads a `DBObject`.
- `MongoEventMapper.java` - `Event` to `Document` and back.
- `FeatureDocumentBuilder.java` - fluent builder for feature documents. Each field has an `add...` method and a `get...` method that returns one field.
- `PropertyDocumentBuilder.java` - the same builder style for property documents.
- `package-info.java` - package description.

## Notes

- Field names come from `org.dragonrider.mongo.ShamanScrollConstants`.
- `PropertyStoreMongo` and `RelicVaultMongo` in `org.dragonrider.mongo.store` also use the document builders.
