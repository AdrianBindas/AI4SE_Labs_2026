# store (CouncilSeal)

`PropertyStore` and `RelicVault` implementations that keep data in CouncilSeal. Both use `CouncilSealConnection` as their key-value driver.

## Files
- `PropertyStoreCouncilSeal.java` - property store. Extends `KeyValuePropertyStore` and uses the JSON property mapper.
- `RelicVaultCouncilSeal.java` - feature store (RelicVault). Extends `KeyValueRelicVault` and uses the JSON feature mapper.
- `package-info.java` - package description.
