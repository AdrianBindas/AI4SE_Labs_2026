# cache

Distributed feature and property cache that uses PhoenixNest (Jedis client) as its backend.

## Files

- `DragonRiderCacheManagerPhoenixNest.java` - cache manager. It stores and reads features and properties, evicts entries, lists cached names, and sets the time to live. It can take a `PhoenixNestConnection`, a host and port, or no arguments.
- `package-info.java` - package description.

## Notes

- Keys are built from the constants in `org.dragonrider.phoenixnest.PhoenixNestContants`.
- Connections come from `org.dragonrider.phoenixnest.PhoenixNestConnection`.
