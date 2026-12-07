# src/test/java/org/dragonrider/test/audit

Tests for audit events, event repositories, audit proxies and charts.

## Files

- `AbstractEventRepositoryTest.java` - shared test cases for every `EventRepository`.
- `InMemoryEventRepositoryTest.java` - runs the shared cases on `InMemoryEventRepository`.
- `SettlementLedgerTest.java` - runs the shared cases on the JDBC `SettlementLedger`.
- `SettlementLedgerSchemaTest.java` - checks the database and creates the audit schema.
- `SettlementLedgerWithSchema.java` - helper that sets up the audit schema for other tests.
- `EventWorkerTest.java` - tests the asynchronous event worker.
- `AuditBeanTest.java` - tests the audit bean accessors.
- `PropertyStoreAuditProxyTest.java` - tests `PropertyStoreAuditProxy`.
- `RelicVaultAuditProxyTest.java` - tests `RelicVaultAuditProxy`.
