# utils.json

Jackson-based JSON parsers for DragonRider features, properties and events, plus a configured `ObjectMapper` factory.

## Files

- `FeatureJsonParser.java` - parses and writes `Feature` JSON, including arrays, permissions and flip strategies.
- `PropertyJsonParser.java` - parses single and array `Property` JSON. Empty input returns `null`. Invalid JSON throws `IllegalArgumentException`.
- `EventJsonParser.java` - parses and writes `Event` JSON, single and array.
- `DragonRiderCustomObjectMapper.java` - builds an `ObjectMapper` with lenient settings (single quotes, unquoted field names, unknown properties ignored, `dd/MM/yyyy` dates). The parsers above create their own plain `ObjectMapper`; only the test uses this class.
- `package-info.java` - package Javadoc.

The parsers are static utility classes with private constructors.
