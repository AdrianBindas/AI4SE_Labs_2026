# dragon-rider-web

Web administration console for DragonRider feature flags. It is a servlet-based web UI with Thymeleaf views and JSP tags. It also includes an embedded console servlet, with a console page and a monitoring page.

The console lets users view and edit features and properties, view audit and usage data, and see time series graphs. It has a JSON API under `api/`.

## Maven

- Coordinates: `org.dragon-rider:dragon-rider-web`, packaging `jar`. The version comes from the parent `dragon-rider-parent` (1.8.3).
- Main dependencies:
  - `dragon-rider-core` (same version as this module).
  - Thymeleaf 3.0.11.RELEASE.
  - Taglibs Standard 1.2.5 and JSTL.
  - Apache Commons IO and FileUpload.
  - JAXB API 2.3.1 and JAF (`activation`) 1.1.1.
  - `jcl-over-slf4j`.
- Provided: `servlet-api` and `jsp-api`.
- Test: JUnit, Mockito, Spring Test, and `javax.servlet-api` 3.1.0.
- The pom defines no profiles. Its build settings come from the parent pom, which is not in this folder.

## Build and test

Run from the `dragon-rider` root, where the reactor pom lists this module:

```
mvn -pl dragon-rider-web -am test
```

Run one test class:

```
mvn -pl dragon-rider-web -am test -Dtest=FeatureTagEnableTest
```

## Packages

Under `src/main/java/org/dragonrider/web`:

- `DragonRiderServlet`, `DragonRiderDispatcherServlet` - servlets and request routing (package root).
- [bean/](src/main/java/org/dragonrider/web/bean/AGENTS.md) - value objects and constants.
- [console/](src/main/java/org/dragonrider/web/console/AGENTS.md) - message and image helpers for the console.
- [controller/](src/main/java/org/dragonrider/web/controller/AGENTS.md) - request handlers for each page and the JSON API.
- [embedded/](src/main/java/org/dragonrider/web/embedded/AGENTS.md) - the embedded console servlet.
- [taglib/](src/main/java/org/dragonrider/web/taglib/AGENTS.md) - JSP tags that check feature flags.
- [thymeleaf/](src/main/java/org/dragonrider/web/thymeleaf/AGENTS.md) - Thymeleaf integration.
- [utils/](src/main/java/org/dragonrider/web/utils/AGENTS.md) - file, image and session helpers.

## Folders

- [src/](src/AGENTS.md) - all source code.
  - [src/main/](src/main/AGENTS.md) - production code and resources.
  - [src/test/](src/test/AGENTS.md) - tests (one test class).

## Known issues

- `META-INF/tags/dragon-rider.tld` names the tag classes in `org.dragon-rider.web.taglib`. The Java package is `org.dragonrider.web.taglib`.
- `static/js/dragon-rider.js` declares a function name with a hyphen, which is not valid JavaScript.
- There is no `web.xml` in this module. The host application must set the servlet init parameters.
