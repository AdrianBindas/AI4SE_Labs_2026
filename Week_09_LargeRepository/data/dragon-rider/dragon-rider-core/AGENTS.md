# dragon-rider-core

Core library of the DragonRider feature toggle framework. It defines features and properties, flipping strategies, feature and property stores, caching, audit events and the XML configuration format.

## Maven

- Coordinates: `org.dragon-rider:dragon-rider-core`, packaging `jar`. The version comes from the parent.
- Parent: `org.dragon-rider:dragon-rider-parent:1.8.3`. Its `pom.xml` is in the repository root.
- Compile dependencies: none declared in this module.
- Test dependencies: JUnit, Mockito (`mockito-all`), HSQLDB, Commons DBCP, Spring JDBC and Jackson Databind.
- `.gitignore` excludes `/target`.

## Build and test

Run from the repository root (`dragon-rider/`):

```
mvn -pl dragon-rider-core test
```

Run from this folder, Maven finds the parent `pom.xml` one level up:

```
mvn test
```

The module pom has no profiles. It sets `license.licenseResolver` to `src/license`.

## Main packages

- `org.dragonrider` - `DragonRider`, the public API class
- `org.dragonrider.core` - `Feature`, `RelicVault` and `ToggleDoctrine`
- `org.dragonrider.store` - in-memory and JDBC feature stores
- `org.dragonrider.property` - typed properties, property stores and factory
- `org.dragonrider.strategy` - flipping strategies, including `el/` and `time/`
- `org.dragonrider.audit` - audit events, publisher and event repositories
- `org.dragonrider.cache` - cache layer and polling
- `org.dragonrider.conf` - XML configuration parser
- `org.dragonrider.security` - authorization interface
- `org.dragonrider.web` - REST API security configuration
- `org.dragonrider.exception`, `mapper`, `utils` - exceptions, mapping interfaces and helpers

## Layout

- [src/](src/AGENTS.md) - all module sources
  - [src/main/](src/main/AGENTS.md) - production code and resources
  - [src/test/](src/test/AGENTS.md) - tests and fixtures
  - [src/license/](src/license/AGENTS.md) - license header template
