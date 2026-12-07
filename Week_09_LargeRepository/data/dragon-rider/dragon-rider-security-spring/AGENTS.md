# dragon-rider-security-spring

Spring Security integration for DragonRider. It supplies an authorisation manager that takes the current user's permissions from Spring's `SecurityContextHolder`.

## Coordinates

- `org.dragon-rider:dragon-rider-security-spring:1.8.3` (version inherited from `dragon-rider-parent`)
- Packaging: jar

## Dependencies

- `dragon-rider-core`
- `spring-context`
- `spring-security-core`, `spring-security-web`, `spring-security-config`
- Test scope: `spring-test`, `junit`, `jcl-over-slf4j`, `logback-classic`

## Build and test

From the repository root:

```
mvn -pl dragon-rider-security-spring -am test
```

`-am` also builds `dragon-rider-core`.

The test class names end in `Tests` (not `Test`). Check that the build runs them.

## Main packages

- `org.dragonrider.security` - `SpringSecurityAuthorisationManager`

## Notes

- The Java tests load configuration under names that do not match the resource files. `FlipSecurityTests` uses `test-dragonrider-security-spring.xml`, and `FlipSecurityTests2` uses `applicationContext-dragonrider-security.xml`. The files are called `test-dragon-rider-security-spring.xml` and `applicationContext-dragon-rider-security.xml`.
- `applicationContext-dragon-rider-security.xml` uses class names with `org.dragon-rider.*`, which are not Java package names. The file may not load as written. This was not run.

## Subfolders

- [src/](src/AGENTS.md) - main and test sources
  - [main/](src/main/AGENTS.md) - the authorisation manager
  - [test/](src/test/AGENTS.md) - security context tests and test configuration
