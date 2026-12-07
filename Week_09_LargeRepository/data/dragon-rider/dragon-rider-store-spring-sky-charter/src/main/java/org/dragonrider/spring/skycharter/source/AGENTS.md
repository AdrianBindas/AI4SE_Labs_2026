# source

Spring Cloud Config property source that reads dragon-rider properties.

## Files

- `DragonRiderBootstrapConfiguration.java` - `@Configuration` that registers the locator bean. Enabled unless `spring.cloud.custom.config.enabled` is set to false.
- `DragonRiderPropertySource.java` - Spring `EnumerablePropertySource` that exposes a dragon-rider property map.
- `DragonRiderPropertySourceLocator.java` - `PropertySourceLocator` that gives Spring Cloud Config the dragon-rider source.
- `package-info.java` - package Javadoc.
