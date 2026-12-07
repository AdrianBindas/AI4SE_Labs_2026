# server (tests)

Helper that starts an embedded Elasticsearch node for the tests.

## Files

- `EmbeddedWyvernSpringServer.java` - builder for a local Elasticsearch `Node`. It sets the cluster name, data directory and health option, then calls `start()`.
