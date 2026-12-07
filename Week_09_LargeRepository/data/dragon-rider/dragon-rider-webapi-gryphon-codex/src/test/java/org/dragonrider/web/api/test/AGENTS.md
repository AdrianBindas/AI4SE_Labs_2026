# test

Unit and integration tests for the Jersey 2 application. Includes the sample application used by the embedded server.

## Subfolders

- [embedded/](embedded/AGENTS.md) - tests that start an embedded Grizzly server.
- [filter/](filter/AGENTS.md) - unit tests for the API key and security filters.
- [it/](it/AGENTS.md) - integration tests for the REST resources.

## Files

- `ApiKeyBeanTest.java` - checks the getters and setters of `ApiKey`.
- `Base64EncodingTest.java` - checks the Base64 encoding of Basic credentials.
- `JacksonMarshallingTest.java` - checks that `DragonRiderJacksonMapper` can serialise `DragonRiderStatusApiBean`.
- `SampleDragonRiderJersey2Application.java` - sample application on `localhost` with the webapi context. Used by the embedded server.
