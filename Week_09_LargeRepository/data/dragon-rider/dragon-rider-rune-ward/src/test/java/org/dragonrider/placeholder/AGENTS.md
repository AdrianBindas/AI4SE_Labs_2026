# placeholder (tests)

Tests for `@dragonriderProperty` substitution in Spring beans.

## Files

- `PlaceHolderTest.java` - Spring test. Checks placeholder replacement inside XML bean definitions and with annotations. Loads `applicationContext-dragonrider-placeholder.xml`, which is not in this module. The file in `src/test/resources` is `applicationContext-dragon-rider-placeholder.xml`.
- `PropertyExotic.java` - `Property<String>` subclass used as a test property.
- `SampleBean.java` - bean with fields that receive placeholder values.
