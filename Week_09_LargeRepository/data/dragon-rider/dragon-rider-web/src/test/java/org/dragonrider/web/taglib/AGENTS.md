# Tag library tests

Unit tests for the feature tags in `org.dragonrider.web.taglib`.

## Files

- `FeatureTagEnableTest.java` - tests `FeatureTagEnable`. Covers rendering with the current execution context and with a new context when the HTTP session is shared.

## Conventions

- JUnit 4 (`@Test`, `@Before`).
- Mockito for the feature context, and Spring test mocks (`MockHttpServletRequest`, `MockPageContext`) for the JSP environment.
- Tests use the `ToggleContext` class from `dragon-rider-core`.
