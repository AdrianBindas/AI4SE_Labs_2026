# utils.mapping

Adapters that store core objects as JSON strings. Each class implements a mapper interface from `dragon-rider-core` (`org.dragonrider.mapper`) and delegates to the JSON parsers.

## Files

- `JsonStringFeatureMapper.java` - `Feature` to and from `String`. Writes with `Feature.toJson()`, reads with `FeatureJsonParser`.
- `JsonStringPropertyMapper.java` - `Property` to and from `String`. Writes with `Property.toJson()`, reads with `PropertyJsonParser`.
- `JsonStringEventMapper.java` - `Event` to and from `String`. Writes with `Event.toJson()`, reads with `EventJsonParser`.

`toStore` returns `null` for `null` input.
