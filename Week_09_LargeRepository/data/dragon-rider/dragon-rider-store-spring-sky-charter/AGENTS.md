# dragon-rider-store-spring-sky-charter

Integration that lets Spring Cloud Config read dragon-rider properties as a property source. It also has a Spring-based `PropertyStore` and an `EnvironmentRepository` stub.

## Status

- `DragonRiderEnvironmentRepository.findOne` is a TODO stub that returns `null`.
- The `spring.factories` entry names a class path that does not match the source package. The bootstrap class may not load as written. Not tested.
- `src/main/resources/application.properties` is empty.

## Maven

- Coordinates: `org.dragon-rider:dragon-rider-store-spring-sky-charter`, packaging `jar`.
- Parent: `org.dragon-rider:dragon-rider-parent:1.6.6-SNAPSHOT`. Other modules use 1.8.3.
- Main dependencies: `dragon-rider-spring-boot-starter`, `dragon-rider-utils-json` (both 1.6.6-SNAPSHOT) and `spring-cloud-config-server` 1.4.6. The pom also has `commons-logging` 1.2.
- Test dependencies: `dragon-rider-test`, JUnit, `jcl-over-slf4j`, Logback and `spring-test`.
- The `guild-charter.version` property is declared but no dependency uses it.

## Build and test

Run from the folder that holds the root `pom.xml`:

```
mvn -pl dragon-rider-store-spring-sky-charter -am test
```

The module has no test sources. I did not run this command while writing this file.

## Packages

- `org.dragonrider.spring.skycharter.source` - bootstrap configuration and property source locator. See [source](src/main/java/org/dragonrider/spring/skycharter/source/AGENTS.md).
- `org.dragonrider.spring.skycharter.store` - Spring-backed property store and environment repository. See [store](src/main/java/org/dragonrider/spring/skycharter/store/AGENTS.md).

## Subfolders

- [src/](src/AGENTS.md) - main code and resources.
- `.springBeans` - Spring IDE project file.
