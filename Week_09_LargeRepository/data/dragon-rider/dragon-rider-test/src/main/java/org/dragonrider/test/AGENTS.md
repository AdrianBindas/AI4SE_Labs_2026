# org.dragonrider.test

Root package for the shared test helpers. It holds the assertion helper and the constants used by the store tests.

## Files

- `AssertDragonRider.java` - fluent assertions on a `DragonRider` instance: feature and property existence, flipped state, and user permission checks.
- `TestsDragonRiderConstants.java` - feature, group, role and property names of the shared test dataset, and the name of the test features file.
- `package-info.java` - package Javadoc.

## Subfolders

- [audit/](audit/AGENTS.md) - base class for event repository tests
- [cache/](cache/AGENTS.md) - base class for cache manager tests
- [propertystore/](propertystore/AGENTS.md) - base class for property store tests
- [security/](security/AGENTS.md) - `DefaultAuthorisationManager` for tests
- [store/](store/AGENTS.md) - base class for relic vault tests
