# commonsconf tests

Tests for the commons configuration bridge.

## Files

- `DragonCharterTest.java` - tests `DragonCharter` as a commons `Configuration`.
- `GuildCharterWithPropertyStoreTest.java` - checks that `DragonCharter` can feed a dragon-rider property store into commons configuration.
- `PropertyStoreGuildCharterTest.java` - runs the shared property store tests (`PropertyStoreTestSupport`) against `PropertyStoreGuildCharter`.

## Notes

- Fixtures are in `src/test/resources`.
