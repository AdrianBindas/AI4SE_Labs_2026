# src/test/java/org/dragonrider/test/store

Tests for the feature stores (`RelicVault` implementations).

## Files

- `CoreRelicVaultTestSupport.java` - abstract base with the shared test cases. Every store test extends it.
- `InMemoryRelicVaultTest.java` - runs the shared cases on `InMemoryRelicVault`.
- `RelicLedgerCoreTest.java` - runs the shared cases on the JDBC `RelicLedger`.
- `RelicLedgerPrefixTest.java` - tests `RelicLedger` with a table name prefix.
- `RelicLedgerSchemaTest.java` - checks the database and creates the feature schema.
- `RelicLedgerErrorTest.java` - tests error handling in `RelicLedger`.
- `RelicLedgerTestInvalidData.java` - tests `RelicLedger` with invalid stored data.
- `RelicLedgerXmlTest.java` - tests import and export of features through `RelicLedger`.
- `JdbcFeatureDataSourceTest.java` - reads features with plain JDBC to check the stored data.
