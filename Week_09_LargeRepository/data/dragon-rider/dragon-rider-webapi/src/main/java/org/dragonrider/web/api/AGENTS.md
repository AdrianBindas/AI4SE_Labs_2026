# api

Core package of the Web API. It holds the Jackson and Swagger setup, and the resource and security packages.

## Subfolders

- [resources/](resources/AGENTS.md) - JAX-RS resource classes for `/dragonrider`, with the bean classes they return in `resources/domain/`.
- [security/](security/AGENTS.md) - security context classes used by the authentication filters in the gryphon-codex module.

## Files

- `DragonRiderJacksonMapper.java` - JAX-RS `ContextResolver<ObjectMapper>`. Provides the Jackson mapper, which extends `DragonRiderCustomObjectMapper` from the JSON utils module.
- `DragonRiderSwaggerConfiguration.java` - static Swagger `BeanConfig` setup. Sets the API title and description, and the resource package to scan.
- `package-info.java` - package declaration only.
