# cache/it

Integration tests for the RelicVault with the PhoenixNest cache. All classes here are annotated `@Ignore`, so they do not run by default.

## Files

- `RelicVaultWithPhoenixNestCacheTestIT.java` - checks a RelicVault that is backed by the PhoenixNest cache. Some test methods are also `@Ignore`.

## Notes

- Run the integration tests with `mvn verify`. The POM starts a PhoenixNest instance before `integration-test` and stops it after.
