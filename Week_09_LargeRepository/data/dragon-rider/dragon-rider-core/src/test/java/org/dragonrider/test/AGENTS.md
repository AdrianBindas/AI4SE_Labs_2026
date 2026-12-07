# src/test/java/org/dragonrider/test

Shared test base classes, assertion helpers and tests for the public `DragonRider` API and for `Feature`.

## Files

- `AbstractDragonRiderTest.java` - base class for tests that use `DragonRider`.
- `TestConstantsDragonRider.java` - constants for the shared test dataset.
- `AssertDragonRider.java` - assertion helpers for features and properties.
- `DefinedPermissionSecurityManager.java` - authorization manager with fixed permissions for tests.
- `DragonRiderTest.java` - tests the operations of `DragonRider`.
- `DragonRiderInitializationTest.java` - tests the `DragonRider` constructors and static access.
- `DragonRider_autocreate_multithreaded_Test.java` - runs parallel operations with auto-create on `DragonRider`.
- `FeatureTest.java` - tests `Feature` initialisation.

## Subfolders

- [audit/](audit/AGENTS.md) - audit event and repository tests
- [cache/](cache/AGENTS.md) - cache tests
- [parser/](parser/AGENTS.md) - XML parser tests
- [property/](property/AGENTS.md) - property and property store tests
- [security/](security/AGENTS.md) - authorization tests
- [store/](store/AGENTS.md) - feature store tests, for in-memory and JDBC stores
- [strategy/](strategy/AGENTS.md) - flipping strategy tests
- [utils/](utils/AGENTS.md) - utility and JDBC helper tests
- [web/](web/AGENTS.md) - web API configuration test
