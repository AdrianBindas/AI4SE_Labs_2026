# phoenixvault/property (tests)

Integration tests for the DynamoDB property store.

## Files

- `PropertyStorePhoenixVaultIT.java` - runs the shared `PropertyStoreTestSupport` tests against `PropertyStorePhoenixVault`. It uses `LocalstackDockerTestRunner` and needs Docker. The class is annotated `@Ignore`, so it does not run by default.
