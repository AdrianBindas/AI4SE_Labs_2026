# security/test

Tests for `SpringSecurityAuthorisationManager`. Each test sets a fake authenticated user with role `ROLE_USER` in the security context. It then checks which features the user can use.

## Files

- `FlipSecurityTests.java` - builds the `DragonRider` from a features file directly, with no Spring context. Test: `testIsAuthenticatedAndAuthorized`.
- `FlipSecurityTests2.java` - loads the Spring context from `src/test/resources` through `@ContextConfiguration`. Test: `testIsAuthenticatedAndAuthorized`.

Both tests expect feature `first` (role `ROLE_USER`) to be allowed and feature `third` (roles `X` and `Y`) to be denied.

See also: [security/](../AGENTS.md) and [test resources](../../../../../resources/AGENTS.md).
