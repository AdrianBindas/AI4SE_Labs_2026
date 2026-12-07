# cglib (tests)

Feature flipping tests with CGLIB proxies, active under the `cglib` Spring profile.

## Files

- `FeatureAdvisorCGLIBTest.java` - Spring test with the `cglib` profile. Runs the same kind of checks as `FeatureAdvisorTest`.
- `AspectConfiguration.java` - Spring configuration for the `cglib` profile. Enables AspectJ auto-proxying with `proxyTargetClass = true`.
- `Aspect.java` - AspectJ aspect bean used by the configuration.
