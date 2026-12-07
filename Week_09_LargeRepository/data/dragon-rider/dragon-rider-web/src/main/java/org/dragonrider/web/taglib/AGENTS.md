# JSP tag library

JSP tags that show or hide content based on a feature flag.

## Files

- `AbstractFeatureTag.java` - base tag. Reads the `featureid` attribute, checks the feature, and stores the result in the `var` variable when set.
- `FeatureTagEnable.java` - tag `enable`. Result is true when the feature is enabled.
- `FeatureTagDisable.java` - tag `disable`. Result is true when the feature is disabled.
- `package-info.java` - package description.

## Notes

- Both tags take `featureid`, `var`, `scope` and `shareHttpSession`. The tag descriptor is in `src/main/resources/META-INF/tags`.
- The tag class names in that descriptor use `org.dragon-rider.web.taglib`. The hyphen is not valid in a Java package name, so the descriptor does not match the package in the source. Check it before using the tags.
