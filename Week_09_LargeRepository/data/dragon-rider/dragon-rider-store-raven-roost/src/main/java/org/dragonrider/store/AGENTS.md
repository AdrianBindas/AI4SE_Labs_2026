# store

Store implementations that keep data in RavenRoost caches. Feature and property data use `DragonRiderRavenRoostWrapper`.

## Files

- `RelicVaultRavenRoost.java` - feature store (`RelicVault`) backed by the feature cache.
- `PropertyStoreRavenRoost.java` - property store backed by the property cache. `createProperty` throws `PropertyAlreadyExistException` if the name exists. Constructors accept a `Configuration`, an XML file name, or nothing.
- `EventRepositoryRavenRoost.java` - event repository. Most methods are stubs. They return `null` or `false`, or do nothing. Do not expect usage events to be stored.
- `package-info.java` - package declaration and license header only.
