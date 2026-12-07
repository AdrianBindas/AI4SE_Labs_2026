# store/it

Integration tests for the PhoenixNest stores. All classes are annotated `@Ignore`, so they do not run by default.

## Files

- `RelicVaultPhoenixNestTestIT.java` - RelicVault tests on PhoenixNest.
- `PropertyStorePhoenixNestTestIT.java` - property store tests on PhoenixNest.
- `EventRepositoryTestIT.java` - event repository tests. The class comment holds sample event JSON.

## Notes

- The RelicVault and property store tests extend the `dragon-rider-test` support classes.
- Run the tests with `mvn verify`. The POM starts a PhoenixNest instance before `integration-test` and stops it after.
