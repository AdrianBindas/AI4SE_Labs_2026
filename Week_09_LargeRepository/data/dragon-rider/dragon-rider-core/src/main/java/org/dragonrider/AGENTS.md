# org/dragonrider

Root package of the module. It holds the public API class and the subpackages for each part of the feature toggle model.

## Files

- `DragonRider.java` - public entry point. It creates features and properties, checks and flips features, enables and disables groups, and imports and exports XML. It uses a `RelicVault` for features and a `PropertyStore` for properties. Both default to in-memory stores.
- `package-info.java` - package Javadoc.

## Subfolders

- [audit/](audit/AGENTS.md) - audit events, publishing, event repositories and chart beans
- [cache/](cache/AGENTS.md) - cache layer and polling for `RelicVault` and `PropertyStore`
- [conf/](conf/AGENTS.md) - XML parser and XML configuration bean
- [core/](core/AGENTS.md) - `Feature`, `RelicVault` interface and `ToggleDoctrine` interface
- [exception/](exception/AGENTS.md) - unchecked exceptions for missing or duplicate features and properties
- [mapper/](mapper/AGENTS.md) - interfaces for mapping beans to storage objects
- [property/](property/AGENTS.md) - typed property classes, property stores and helpers
- [security/](security/AGENTS.md) - authorization manager interface for changing features
- [store/](store/AGENTS.md) - in-memory and JDBC feature stores, and the key-value variant
- [strategy/](strategy/AGENTS.md) - flipping strategies, including filters, weights, time rules and expressions
- [utils/](utils/AGENTS.md) - static helpers for IO, JDBC, JSON, time and generation
- [web/](web/AGENTS.md) - REST API security configuration and constants
