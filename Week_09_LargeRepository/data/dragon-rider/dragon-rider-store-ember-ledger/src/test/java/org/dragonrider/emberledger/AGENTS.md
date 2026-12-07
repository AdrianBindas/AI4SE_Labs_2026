# Tests (EmberLedger)

Tests for the EmberLedger (Archaius) property store integration.

## Files
- `PropertyStoreAsEmberLedgerInputTest.java` - sets up Archaius with a DragonRider property store as its input source.
- `PropertyStoreEmberLedgerCommonsConfTest.java` - runs the shared property store tests with a commons-configuration source. Some methods are `@Ignore`d.
- `PropertyStoreEmberLedgerPolledSourceTest.java` - runs the shared property store tests through a polled source. Some methods are `@Ignore`d.
