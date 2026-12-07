# src/test/java/org/dragonrider/test/property

Tests for properties, property factories and property stores.

## Files

- `AbstractPropertyStoreJunitTest.java` - shared test cases for every `PropertyStore`.
- `InMemoryPropertiesStoreTest.java` - runs the shared cases on `InMemoryPropertyStore`.
- `EstateLedgerTest.java` - runs the shared cases on the JDBC `EstateLedger`.
- `EstateLedgerPrefixTest.java` - tests `EstateLedger` with a table name prefix.
- `EstateLedgerSchemaTest.java` - checks the database and creates the property schema.
- `EstateLedgerErrorTest.java` - tests error handling in `EstateLedger`.
- `PropertyTest.java` - tests the base `Property` behaviour.
- `MultiValuedPropertyTest.java` - tests the multi-value property classes.
- `PropertyFactoryTest.java` - tests `PropertyFactory`.
- `CardinalPoint.java` - test property type used by the tests.
