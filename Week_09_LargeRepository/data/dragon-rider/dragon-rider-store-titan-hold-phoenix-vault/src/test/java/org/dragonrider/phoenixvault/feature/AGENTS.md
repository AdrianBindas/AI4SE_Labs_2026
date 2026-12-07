# phoenixvault/feature (tests)

Integration tests for the DynamoDB feature store.

## Files

- `RelicVaultPhoenixVaultIT.java` - runs the shared `RelicVaultTestSupport` tests against `RelicVaultPhoenixVault`. It uses `LocalstackDockerTestRunner` and needs Docker. The class is annotated `@Ignore`, so it does not run by default.
