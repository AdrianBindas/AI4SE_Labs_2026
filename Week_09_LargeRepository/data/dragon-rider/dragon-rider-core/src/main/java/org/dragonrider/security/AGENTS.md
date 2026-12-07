# security

Permission checks for changing features.

## Files

- `AuthorizationsManager.java` - interface. A flip is allowed only if the current user is allowed to make it.
- `AbstractAuthorizationManager.java` - base class with shared helpers, including serialisation.
- `package-info.java` - package Javadoc.

Test implementation: `DefinedPermissionSecurityManager` in `src/test/java`.
