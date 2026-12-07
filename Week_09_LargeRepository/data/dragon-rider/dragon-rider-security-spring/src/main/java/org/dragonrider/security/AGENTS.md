# security

Spring Security implementation of the DragonRider authorisation manager.

## Files

- `SpringSecurityAuthorisationManager.java` - extends `AbstractAuthorizationManager`. It reads the current user from Spring's `SecurityContextHolder`:
  - `getCurrentUserPermissions()` returns the granted authorities of the current user. For an anonymous user it returns an empty set.
  - `listAllPermissions()` returns the same set as `getCurrentUserPermissions()`.
  - `getCurrentUserName()` returns the authentication name, or `anonymous`.
- `package-info.java` - package Javadoc: "Implementation of AuthorisationManager using SpringSecurity."

Set it on a `DragonRider` instance with `setAuthorizationsManager(...)`.

See also: [org/dragonrider/](../AGENTS.md).
