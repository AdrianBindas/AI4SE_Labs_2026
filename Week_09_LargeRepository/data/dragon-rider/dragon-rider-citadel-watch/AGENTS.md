# dragon-rider-citadel-watch

JMX (CITADELWATCH) management beans for DragonRider features. The main bean, `DRAGONRIDERMBean`, lets a JMX client read and change feature states and roles. A second bean wraps a `RelicVault`. The client classes are empty stubs.

## Coordinates

- `org.dragon-rider:dragon-rider-citadel-watch:1.8.3` (version inherited from `dragon-rider-parent`)
- Packaging: jar

## Dependencies

- `dragon-rider-core`
- `spring-context` (annotations and the Spring JMX export)
- Test scope: `dragon-rider-test`, `spring-test`, `junit`, `jcl-over-slf4j`, `logback-classic`

## Build and test

From the repository root:

```
mvn -pl dragon-rider-citadel-watch -am test
```

`-am` also builds the modules this one depends on (`dragon-rider-core` and `dragon-rider-test`).

## Main packages

- `org.dragonrider.citadelwatch` - `DRAGONRIDERMBean` (object name `org.dragonrider.citadelwatch:type=DRAGONRIDER`) and `RelicVaultMBeanSpring`
- `org.dragonrider.citadelwatch.client` - empty stubs for remote stores

## Notes

- `README.md` gives the object name `org.dragon-rider.citadel-watch:type=DRAGONRIDER` and some method names that differ from the code. The annotations in the Java source are the reference.
- `DRAGONRIDERMBeanTest` loads a Spring context file under a name that does not match the file in `src/test/resources`. Check the name before running the test.

## Subfolders

- [src/](src/AGENTS.md) - main and test sources
  - [main/](src/main/AGENTS.md) - MBeans and client stubs
  - [test/](src/test/AGENTS.md) - MBean tests, sample class and test configuration
