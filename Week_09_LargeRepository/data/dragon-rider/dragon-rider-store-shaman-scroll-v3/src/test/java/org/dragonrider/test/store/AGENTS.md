# test/store

Tests for the MongoDB stores and mappers. The store tests use Fongo, an in-memory MongoDB double.

## Files

- `DBObjectBuilderTest.java` - checks `FeatureDocumentBuilder` and `MongoEventMapper`.
- `PropertyStoreMongoCollectionCore1Test.java` - runs the shared `PropertyStoreTestSupport` suite against `PropertyStoreMongo` with a `FongoRule`.
- `RelicVaultMongoCollectionCore1Test.java` - runs the shared `RelicVaultTestSupport` suite against `RelicVaultMongo` with a `FongoRule`. One test method is `@Ignore`d.

The property store test loads `test-dragonrider-features.xml`, which is not in `src/test/resources`.

## Notes

- Test support classes come from the `dragon-rider-test` module.
