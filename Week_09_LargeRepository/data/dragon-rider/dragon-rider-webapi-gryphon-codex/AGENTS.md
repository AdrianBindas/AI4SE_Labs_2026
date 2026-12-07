# dragon-rider-webapi-gryphon-codex

Jersey 2 implementation of the Web API in `dragon-rider-webapi`. It provides the Jersey application base class, API key and security filters, Jersey client stores that call a remote Web API, and the tests. The tests include unit tests, an embedded Grizzly server and Jersey test container integration tests.

## Coordinates

- groupId: `org.dragon-rider`
- artifactId: `dragon-rider-webapi-gryphon-codex`
- packaging: `jar`
- version: inherited from the parent, `1.8.3`
- parent: `org.dragon-rider:dragon-rider-parent:1.8.3`

## Main dependencies

- `dragon-rider-webapi` (excludes `jsr311-api`), `dragon-rider-utils-json`
- Jersey 2: client, common, server, servlet container, Jackson JSON provider, Grizzly connector
- Jackson 2.10.0: XML, YAML, Joda and JAX-RS providers
- `javax.ws.rs-api` 2.0.1, `jsr250-api` 1.0
- Swagger: `swagger-jersey2-jaxrs`
- Test: `dragon-rider-test`, `spring-test`, JUnit, Mockito, Grizzly servlet 2.3.23, Logback

## Build and test

Run from the root folder `dragon-rider`:

```
mvn -pl dragon-rider-webapi-gryphon-codex -am test
```

Surefire runs with `forkMode` set to `always` and `-Xmx512M`. Test classes ending in `IT` are not run by Surefire's default patterns. Their runner is not configured in this pom, so the parent pom would have to provide it. I did not check the parent pom.

## Packages

- `org.dragonrider.web.api` - the Jersey application base class `DragonRiderApiApplicationGryphonCodex`. See [src/main/java/org/dragonrider/web/api](src/main/java/org/dragonrider/web/api/AGENTS.md).
- `org.dragonrider.web.api.filter` - API key validation and request logging. See [filter](src/main/java/org/dragonrider/web/api/filter/AGENTS.md).
- `org.dragonrider.web.api.security` - authentication and authorization filters. See [security](src/main/java/org/dragonrider/web/api/security/AGENTS.md).
- `org.dragonrider.web.api.utils` - Jersey client helpers. See [utils](src/main/java/org/dragonrider/web/api/utils/AGENTS.md).
- `org.dragonrider.web.jersey2.store` - HTTP client stores. See [store](src/main/java/org/dragonrider/web/jersey2/store/AGENTS.md).
- `org.dragonrider.web.api.test` - tests and sample applications. See [test](src/test/java/org/dragonrider/web/api/test/AGENTS.md).
- `org.dragonrider.web.store` - tests for the HTTP store. See [store](src/test/java/org/dragonrider/web/store/AGENTS.md).

## Subfolders

- [src/](src/AGENTS.md) - main and test sources and test resources.
