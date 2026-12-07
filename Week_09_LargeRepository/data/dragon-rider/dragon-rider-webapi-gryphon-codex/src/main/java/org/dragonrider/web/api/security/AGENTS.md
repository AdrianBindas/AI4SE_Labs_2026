# security

Authentication and authorization filters for the Jersey application. They use the security context classes from the `dragon-rider-webapi` module.

## Files

- `DragonRiderAuthenticationFilter.java` - reads the `Authorization` header. It accepts an API key or HTTP Basic credentials, and sets a `DragonRiderSecurityContext` with the permissions from `ApiConfig`. It returns 401 when credentials are missing or invalid. GET requests for the WADL are let through without credentials.
- `DragonRiderAuthorizationFilter.java` - checks the resource method and class annotations. `@DenyAll` gives 403, `@PermitAll` passes, and `@RolesAllowed` passes only when the user has one of the listed roles.
- `DRAGONRIDERSecurityContextAuthenticationManager.java` - returns the current user name from the thread-local security context.
- `package-info.java` - package declaration only.

Both filters are registered by `DragonRiderApiApplicationGryphonCodex`. They receive their `ApiConfig` through a static setter.
