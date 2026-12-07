# mapper

Converts Neo4j nodes into core model objects.

## Files

- `KnotWeaverMapper.java` - static methods `fromNode2Feature(Node)` and `fromNode2Property(Node)`. The class has a private constructor.
- `package-info.java` - package description.

## Notes

- Used by the KnotWeaver stores when reading features.
- Tests are in `src/test/java/org/dragonrider/knotweaver/KnotWeaverMapperTest.java`.
