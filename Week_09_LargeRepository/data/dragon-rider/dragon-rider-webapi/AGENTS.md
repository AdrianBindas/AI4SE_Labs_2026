# dragon-rider-webapi

REST API definitions for DRAGONRIDER. The module holds JAX-RS resources under `/dragonrider` for status, the feature store, groups, the property store, the store cache and monitoring. It also holds the JSON beans for these resources and the Swagger setup. The module has no Jersey dependency. The Jersey 2 application and the security filters are in `dragon-rider-webapi-gryphon-codex`.

## Coordinates

- groupId: `org.dragon-rider`
- artifactId: `dragon-rider-webapi`
- packaging: `jar`
- version: inherited from the parent, `1.8.3`
- parent: `org.dragon-rider:dragon-rider-parent:1.8.3`

## Main dependencies

- `dragon-rider-core` and `dragon-rider-utils-json` (same version as the module)
- `jsr311-api` (optional)
- Swagger: `swagger-annotations`, `swagger-jaxrs`
- Jackson: `jackson-annotations`
- `jsr250-api` 1.0
- JUnit (test scope). The module has no test sources.

## Build and test

Run from the root folder `dragon-rider`:

```
mvn -pl dragon-rider-webapi -am install
mvn -pl dragon-rider-webapi -am test
```

`-am` also builds the sibling modules this one depends on. The module's pom has no profiles.

## Packages

- `org.dragonrider.web.api` - Jackson mapper and Swagger configuration. See [src/main/java/org/dragonrider/web/api](src/main/java/org/dragonrider/web/api/AGENTS.md).
- `org.dragonrider.web.api.resources` - JAX-RS resource classes. Each one is annotated with `@Path` and `@Api`. Most also have `@RolesAllowed`. See [src/main/java/org/dragonrider/web/api/resources](src/main/java/org/dragonrider/web/api/resources/AGENTS.md).
- `org.dragonrider.web.api.resources.domain` - JSON bean classes. See [src/main/java/org/dragonrider/web/api/resources/domain](src/main/java/org/dragonrider/web/api/resources/domain/AGENTS.md).
- `org.dragonrider.web.api.security` - security context and holder. See [src/main/java/org/dragonrider/web/api/security](src/main/java/org/dragonrider/web/api/security/AGENTS.md).

Role constants and `ApiConfig` are in `dragon-rider-core`, package `org.dragonrider.web`.

## Subfolders

- [src/](src/AGENTS.md) - all sources of the module.
