# resources

Test configuration files.

## Files

- `dragon-rider.xml` - sample feature definitions with parameters, flip strategies and a role. The Java tests I checked do not load it. They use `test-dragonrider-features.xml` from the `dragon-rider-test` module.
- `spring-context.xml` - Spring bean definitions for `DragonRider` and `RelicVaultHttp`. No Java test references it.
- `test-WebApi-context.xml` - Spring bean definitions for an in-memory store and a relic vault resource. It loads `test-WebApi-dragon-rider.xml`, which is not in this module. No Java test references it.

The class names in these files use the package `org.dragon-rider`. The Java packages are `org.dragonrider`, so these names may not resolve.
