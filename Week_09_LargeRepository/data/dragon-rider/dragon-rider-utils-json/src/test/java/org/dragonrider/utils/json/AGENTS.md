# utils.json tests

JUnit tests for the JSON parsers and the object mapper.

## Files

- `FeatureJsonParserTest.java` - round-trips features and feature arrays. Checks empty and invalid input.
- `PropertyJsonParserTest.java` - checks empty and invalid input, and parses a full property JSON.
- `EventJsonParserTest.java` - round-trips events and event arrays.
- `CustomObjectMapperTest.java` - checks that `DragonRiderCustomObjectMapper` can be created.

## Notes

- The feature and event tests load `test-dragonrider-parser.xml`. The resource file in this module is `test-dragon-rider-parser.xml`, so the names differ.
