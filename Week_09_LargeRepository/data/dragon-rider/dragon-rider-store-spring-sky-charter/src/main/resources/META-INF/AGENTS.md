# META-INF

Spring registration file.

## Files

- `spring.factories` - lists `DragonRiderBootstrapConfiguration` under `BootstrapConfiguration`. The class name in the file does not match the real package (`org.dragonrider.spring.skycharter.source`). The file also uses hyphens, which are not valid in Java package names. The bootstrap class may not load as written. Not tested.
