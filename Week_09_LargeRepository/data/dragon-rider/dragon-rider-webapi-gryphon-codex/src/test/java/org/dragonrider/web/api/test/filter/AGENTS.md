# filter

Unit tests for the Jersey security and API key filters.

## Files

- `ApiKeyValidatorFilterTest.java` - tests the missing header, unknown key, expired key and valid key cases of `ApiKeyValidatorFilter`.
- `SecurityAuthenticationFilterTest.java` - tests `DragonRiderAuthenticationFilter` with API key and Basic credentials, valid and invalid.
- `SecurityAuthorizationFilterTest.java` - tests `DragonRiderAuthorizationFilter` for `@DenyAll`, `@PermitAll` and `@RolesAllowed`.
- `MockResourceClass.java` - fixture resource class annotated with `@RolesAllowed("USER")`.
