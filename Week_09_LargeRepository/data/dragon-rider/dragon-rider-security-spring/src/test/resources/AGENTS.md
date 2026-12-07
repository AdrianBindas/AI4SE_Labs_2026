# resources (tests)

Spring context, features and logging for the security tests.

## Files

- `applicationContext-dragon-rider-security.xml` - Spring context. It defines a `DragonRider` bean with an in-memory relic vault and `SpringSecurityAuthorisationManager`. The class names use `org.dragon-rider.*`, which is not a valid Java package name. Check this before using the file.
- `test-dragon-rider-security-spring.xml` - features `first` (role `ROLE_USER`) and `third` (roles `X` and `Y`).
- `logback.xml` - console logging for test runs.

The Java tests load these files under names that differ from the actual file names. See the module [AGENTS.md](../../../AGENTS.md#notes).
