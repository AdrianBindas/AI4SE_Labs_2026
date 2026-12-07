# store (tests)

Store tests for the Elasticsearch implementations. All three classes are annotated `@Ignore`, so they do not run by default.

## Files

- `RelicVaultWyvernSpringTest.java` - runs the shared `RelicVaultTestSupport` suite against `RelicVaultWyvernSpring`.
- `PropertyStoreWyvernSpringTest.java` - runs the shared `PropertyStoreTestSupport` suite against `PropertyStoreWyvernSpring`.
- `EventRepositoryWyvernSpringTest.java` - runs the shared `EventRepositoryTestSupport` suite against `EventRepositoryWyvernSpring`.

## Notes

- Each test class has a `TemporaryFolder` class rule and sets up its connection in `@BeforeClass`.
- The property store and feature store tests load `test-dragonrider-features.xml`, which is not in `src/test/resources`.
