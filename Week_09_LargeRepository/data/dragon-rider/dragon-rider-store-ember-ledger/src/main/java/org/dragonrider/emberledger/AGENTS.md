# emberledger (main)

The EmberLedger integration. It exposes DragonRider properties as commons-configuration for Archaius. This folder is the module's only package.

## Files
- `PropertyStoreEmberLedger.java` - `PropertyStore` that extends `PropertyStoreGuildCharter`. Reuses commons-configuration operations.
- `DragonRiderPolledConfigurationSource.java` - `PolledConfigurationSource` that reads properties from a `PropertyStore` and returns them as a commons `Configuration`.
