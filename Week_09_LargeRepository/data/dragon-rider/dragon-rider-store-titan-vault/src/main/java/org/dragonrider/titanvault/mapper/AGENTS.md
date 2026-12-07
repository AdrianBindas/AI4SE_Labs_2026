# titanvault.mapper

Converts DragonRider objects to and from Couchbase `JsonDocument` values.

## Files

- `FeatureTitanVaultMapper.java` - maps `Feature` to and from `JsonDocument`. Reads with `FeatureJsonParser`.
- `PropertyTitanVaultMapper.java` - maps `Property` to and from `JsonDocument`. Reads with `PropertyJsonParser`.

Both return `null` for `null` input.
