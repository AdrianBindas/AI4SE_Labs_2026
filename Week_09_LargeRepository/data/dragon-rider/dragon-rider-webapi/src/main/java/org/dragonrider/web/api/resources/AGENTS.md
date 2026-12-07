# resources

JAX-RS resource classes for the Web API. They map paths under `/dragonrider` to HTTP methods. Most classes are annotated with `@RolesAllowed` (`ROLE_READ` or `ROLE_WRITE`). The authorization filter in `dragon-rider-webapi-gryphon-codex` checks these. `MonitoringResource` has no `@RolesAllowed`.

## Subfolders

- [domain/](domain/AGENTS.md) - JSON bean classes returned by the resources.

## Files

- `AbstractResource.java` - base class. Injects the `DragonRider` instance, `UriInfo` and `Request`, and gives access to the event repository, relic vault and property store.
- `DragonRiderResource.java` - root `/dragonrider`: status, security status, and `check/{uid}` (GET and POST).
- `FeatureResource.java` - `/dragonrider/store/features/{uid}`: GET, PUT, DELETE, and POST operations to enable or disable, grant or remove roles, and add or remove groups.
- `GroupResource.java` - `/dragonrider/store/groups/{groupName}`: GET, enable and disable.
- `MonitoringResource.java` - `/dragonrider/monitoring`: monitoring data for all features, and for one feature at `/{uid}`.
- `PropertyResource.java` - `/dragonrider/propertyStore/properties/{name}`: GET, PUT, DELETE and update.
- `PropertyStoreResource.java` - `/dragonrider/propertyStore`: store information, property list, clear, create schema, and cache status and clear.
- `RelicVaultResource.java` - `/dragonrider/store`: store information, feature and group lists, clear, create schema, and cache status and clear.
- `RuntimeExceptionMapper.java` - JAX-RS exception mapper. Returns the exception message as `text/plain`, with an HTTP status chosen from the exception.
- `package-info.java` - package declaration only.
