# knotweaver (tests)

JUnit 4 tests for the KnotWeaver stores and mapper. They run on an embedded, in-memory Neo4j database.

## Files

- `KnotWeaverMapperTest.java` - node-to-feature mapping and relationship handling in `KnotWeaverMapper`.
- `PropertyStoreKnotWeaverTest.java` - runs the shared `PropertyStoreTestSupport` suite against `PropertyStoreKnotWeaver`.
- `RelicVaultKnotWeaverTest.java` - runs the shared `RelicVaultTestSupport` suite against `RelicVaultKnotWeaver`.
- `RelicVaultKnotWeaverLimitTest.java` - group handling: deleting the last element, changing a group, and removing from an unknown group (expects `GroupNotFoundException`).
- `RelicVaultKnotWeaverSchemaTest.java` - `createSchema()`.

## Notes

- Test support classes come from the `dragon-rider-test` module.
- Tests use `TestGraphDatabaseFactory().newImpermanentDatabaseBuilder()`. Each test class creates and closes its own database in `@BeforeClass` and `@AfterClass`.
