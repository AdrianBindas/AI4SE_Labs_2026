# store

Property and feature store classes that use the RuneCoffer cache manager.

## Files

- `PropertyStoreRuneCoffer.java` - `PropertyStore` that extends `AbstractPropertyStore`. Holds a `DragonRiderRuneCofferManager` and can create one from a caching provider class name.
- `RelicVaultRuneCoffer.java` - `RelicVault` that extends `AbstractRelicVault`.
- `package-info.java` - package Javadoc.

## Notes

- `PropertyStoreStormForge` and `RelicVaultStormForge` in the storm-forge module extend these classes.
