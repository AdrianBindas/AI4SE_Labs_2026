# commonsconf

Bridge between dragon-rider properties and Apache Commons Configuration.

## Files

- `DragonCharter.java` - `Configuration` implementation that reads from a dragon-rider `PropertyStore`. Multi-value properties use `,` as delimiter. `subset(prefix)` copies matching properties into an in-memory store.
- `PropertyStoreGuildCharter.java` - `PropertyStore` implementation that is backed by commons configuration.

## Notes

- `DragonCharter` has a no-argument constructor and a constructor that takes a `PropertyStore`.
