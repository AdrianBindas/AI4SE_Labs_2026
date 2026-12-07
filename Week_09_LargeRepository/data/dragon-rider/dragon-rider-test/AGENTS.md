# dragon-rider-test

Shared test helpers for the DragonRider feature-toggle modules. The main sources hold base classes and mocks that store and other modules extend to run the same tests. The test sources check those helpers.

## Coordinates

- `org.dragon-rider:dragon-rider-test:1.8.3` (version inherited from `dragon-rider-parent`)
- Packaging: jar

## Dependencies

- `dragon-rider-core` (the feature model and store interfaces)
- `jcl-over-slf4j` and `logback-classic` (logging)
- `junit`
- Test scope only: `hsqldb`, `mockito-all`, `spring-jdbc`

## Build and test

From the repository root (the parent of this module):

```
mvn -pl dragon-rider-test -am test
```

`-am` also builds `dragon-rider-core`, which this module needs. Unit tests run during the `test` phase. Files named `*IT.java` are excluded there and run in the `integration-test` phase.

## Main packages

- `org.dragonrider.test` - `AssertDragonRider`, `TestsDragonRiderConstants`
- `org.dragonrider.test.audit` - event repository base test
- `org.dragonrider.test.cache` - cache manager base test
- `org.dragonrider.test.propertystore` - property store base test
- `org.dragonrider.test.security` - `DefaultAuthorisationManager`
- `org.dragonrider.test.store` - relic vault base test

## Subfolders

- [src/](src/AGENTS.md) - main and test sources
  - [main/](src/main/AGENTS.md) - helper classes and resources
  - [test/](src/test/AGENTS.md) - tests for the helpers
