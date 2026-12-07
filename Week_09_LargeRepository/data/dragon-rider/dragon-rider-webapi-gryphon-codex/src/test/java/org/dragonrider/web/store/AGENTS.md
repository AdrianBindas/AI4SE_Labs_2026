# store

Tests for `RelicVaultHttp`, the HTTP client implementation of the feature store.

## Files

- `RelicVaultHttpTest.java` - runs the shared relic vault test support against `RelicVaultHttp`. It uses `RelicVaultHttpTestIT` as the Jersey test container.
- `RelicVaultHttpTestIT.java` - Jersey test container for `RelicVaultHttp`. Extends `AbstractWebResourceTestIT`.
