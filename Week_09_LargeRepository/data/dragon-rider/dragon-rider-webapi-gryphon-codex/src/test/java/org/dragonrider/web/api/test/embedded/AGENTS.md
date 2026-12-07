# embedded

Integration tests that start an embedded Grizzly HTTP server. The server runs the sample Jersey application on localhost.

## Files

- `AbstractEmbeddedGrizzlyIntegrationTest.java` - `@BeforeClass` starts the Grizzly server with a servlet container, and a Jersey client. Stops the server after the tests.
- `DRAGONRIDERIntegrationTest.java` - subclass with one test that calls `GET /dragonrider`.
