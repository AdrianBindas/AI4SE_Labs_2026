# terracotta/it

Integration test for the feature store against a Terracotta server.

## Files

- `RelicVaultTerracottaTestIT.java` - extends the shared `RelicVaultTestSupport`. The class is annotated `@Ignore`, so it does not run as written. The module pom sets `tc-config.xml` as a system property for it.
