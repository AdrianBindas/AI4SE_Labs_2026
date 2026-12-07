# awsssm.store tests

Tests for `PropertyStoreTitanHoldGRIFFINSEAL`. Both classes carry `@Ignore`, so they are skipped unless the annotation is removed.

## Files

- `PropertyStoreTitanHoldGRIFFINSEALTest.java` - store checks from the shared `PropertyStoreTestSupport`, plus constructor tests for invalid paths (no leading `/`, trailing `/`).
- `PropertyStoreTitanHoldGRIFFINSEALIT.java` - integration test against the live Parameter Store. Needs AWS credentials and region set in the environment. Loads `dragonrider-properties.xml` and `sponge-bob.xml` by name.
