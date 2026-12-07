# test/store

Tests for the Willow Ledger stores. Most tests extend the shared support classes from `dragon-rider-test` (`RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`). Each test builds an embedded database from SQL scripts in `src/test/resources`.

## Files

- `TestWillowLedgerErrors.java` - checks that `TreasuryLedger` and `CustodyLedger` throw `IllegalStateException` when no data source is set.
- `WillowLedgerRelicVaultTest.java` - feature store tests on the default schema.
- `WillowLedgerRelicVaultPrefixTest.java` - feature store tests on the prefixed schema (`ddl-prefix-*.sql`).
- `WillowLedgerRelicVaultTestInitXml.java` - feature store tests that create `TreasuryLedger` with the no-argument constructor.
- `WillowLedgerEmbedDataSourceStoreTest.java` - feature store tests on an embedded data source.
- `WillowLedgerXMLDataSourceStoreTest.java` - feature store tests with the Spring context loaded from `applicationContext-jdbc-test.xml`.
- `WillowLedgerPropertyStoreTest.java` - property store tests on the default schema.
- `WillowLedgerPropertyStorePrefixTest.java` - property store tests on the prefixed schema.
- `WillowLedgerEventRepositoryTest.java` - event repository tests against `AuditLedger`.
- `WillowLedgerStoresCreateSchema.java` - checks that `createSchema()` creates the expected tables, with and without a database schema name.
