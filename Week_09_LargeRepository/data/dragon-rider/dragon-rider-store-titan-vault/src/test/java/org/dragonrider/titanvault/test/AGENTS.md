# titanvault.test

Shared store tests run against the Couchbase-backed stores. Both classes carry `@Ignore` and need a running Couchbase server.

## Files

- `PropertyStoreTitanVaultTest.java` - runs the property store tests against `PropertyStoreTitanVault`. Imports `test-dragonrider-features.xml`, which is not in this module.
- `RelicVaultTitanVaultTest.java` - runs the feature store tests against `RelicVaultTitanVault`. Connects to a local node and imports `dragonrider.xml`.
