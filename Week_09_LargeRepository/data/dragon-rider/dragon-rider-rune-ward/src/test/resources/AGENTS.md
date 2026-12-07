# resources (test)

Spring XML contexts and a DRAGONRIDER fixture file used by the tests.

## Files

- `applicationContext-dragon-rider-placeholder.xml` - component scan, a `dragon-rider` setup tag, a `property-placeholder` tag and a `SampleBean`. The Java test loads `applicationContext-dragonrider-placeholder.xml`, a different name.
- `applicationContext-dragon-rider-rune-ward-test.xml` - component scan and a `DragonRider` bean. The Java tests load `applicationContext-dragonrider-runeward-test.xml`, a different name.
- `applicationContext-no-annotation.xml` - XML-only beans with `FeatureAdvisor` and `FeatureAutoProxy`. Used by `RuneWardWithoutAnnotationTest`.
- `dragon-rider-test.xml` - sample features and properties.
- `springctx-dragonridertags-1.xml`, `-2.xml`, `-3.xml` - contexts that use the `dragon-rider` tag.

## Notes

- Some test class names in `src/test/java` do not match the file names here. Fix one side before the tests can load their contexts.
