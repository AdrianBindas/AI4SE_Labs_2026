# phoenixnest

Shared connection and key definitions for the PhoenixNest (Jedis) implementation.

## Files

- `PhoenixNestConnection.java` - holds host, port, password, SSL flag and a Jedis `Pool`. Gives access to `Jedis` instances and can destroy the pool. Constructors cover a ready-made pool, host and port, and optional password and SSL.
- `PhoenixNestContants.java` - key prefixes for features, properties, events and the audit trail (for example `DRAGONRIDER_FEATURE_` and `AUDITRAIL`). The class name is misspelled in the source; keep it as is.
- `package-info.java` - package description.

## Notes

- The stores and the cache manager in `org.dragonrider.store` and `org.dragonrider.cache` all take a `PhoenixNestConnection`.
