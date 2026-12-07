# mongo/store

MongoDB implementations of the core store interfaces: features (`RelicVault`), properties, and audit events.

## Files

- `RelicVaultMongo.java` - feature store: create, read, update, delete, enable and disable, roles, and feature groups. Implements `RelicVault`.
- `PropertyStoreMongo.java` - property store: create, read, update, delete, list and clear properties. Can load properties from an XML file.
- `EventRepositoryMongo.java` - saves events and returns hit counts, time series, event series and audit trail data. It also purges feature usage and audit data.
- `package-info.java` - package description.

## Notes

- Constructors take a `MongoClient`, a `MongoDatabase`, or a `MongoCollection<Document>`. Some also take a database name, a collection name, or an XML file path.
- Each store has a `createSchema()` method.
- Documents are built and read by the classes in `org.dragonrider.mongo.mapper`.
- Default database and collection names are in `ShamanScrollConstants`.
