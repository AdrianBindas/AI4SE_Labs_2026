# core

Core types of the feature toggle model.

## Files

- `Feature.java` - a feature flag with a unique id, an enabled flag, a group, permissions, a flipping rule and custom properties.
- `RelicVault.java` - interface for storing and reading features.
- `ToggleDoctrine.java` - interface for a flipping rule. Each feature has one. It decides whether the feature is flipped.
- `ToggleContext.java` - holds the data passed to a `ToggleDoctrine` during evaluation.
- `package-info.java` - package Javadoc.

Storage implementations are in `store/`. Flipping strategies are in `strategy/`.
