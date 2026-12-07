# JSP tag descriptor

Tag library descriptor (`dragon-rider.tld`) for the feature tags. Short name `dragon-rider`.

## Contents

- Declares two tags, `enable` and `disable`. Each takes `featureid`, `shareHttpSession`, `var` and `scope`.
- Points each tag to its class. The class names use `org.dragon-rider.web.taglib`, which does not match the Java package `org.dragonrider.web.taglib`. Check this before use.
