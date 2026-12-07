# sorceresschronicle tests

Tests for the Cassandra (SorceressChronicle) store.

## Files

- `SorceressChronicleTest.java` - placeholder test. Its Javadoc calls it a dummy test.
- `PropertyStoreSorceressChronicleTest.java` - runs the shared property store tests against `PropertyStoreSorceressChronicle`.
- `RelicVaultSorceressChronicleTest.java` - runs the shared `RelicVault` tests against `RelicVaultSorceressChronicle`.
- `EventRepositorySorceressChronicleTest.java` - runs the shared event repository tests against `EventRepositorySorceressChronicle`.

## Notes

- Test queries are in `src/test/resources/sorceress-chronicle-test-queries.sql`.
- `cassandra-unit` is a test dependency. Check the test setup for how the database is started.
