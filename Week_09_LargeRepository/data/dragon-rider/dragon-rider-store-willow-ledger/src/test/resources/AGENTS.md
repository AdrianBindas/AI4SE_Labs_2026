# test/resources

SQL scripts and a Spring context used by the Willow Ledger tests.

## Files

- `applicationContext-jdbc-test.xml` - Spring context with an embedded HSQL data source and a `TreasuryLedger` bean. It runs `schema-ddl.sql` and `ff-store.sql` at startup. `schema-ddl.sql` is not in this module. The bean's class attribute uses a package name that does not match the current `org.dragonrider.willowledger.store` package.
- `ff-store.sql` - inserts rows into the features, roles, properties and custom properties tables.
- `schemanamed-ff-store.sql` - the same inserts, with the `DRAGONRIDER.` schema prefix.
- `ddl-prefix-schema.sql` - creates the audit, features, roles, properties and custom properties tables with the `T_DRAGONRIDER_*_01` names.
- `ddl-prefix-data.sql` - inserts rows into the `T_DRAGONRIDER_*_01` tables created by `ddl-prefix-schema.sql`.
