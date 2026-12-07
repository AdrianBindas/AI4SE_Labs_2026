# store (DragonHoard)

Store implementations. They use `DragonHoardConnection` and the views in the parent package.

## Files
- `PropertyStoreDragonHoard.java` - property store over `DragonHoardPropertyView`. Extends `AbstractPropertyStore`.
- `RelicVaultDragonHoard.java` - feature store (RelicVault) over `DragonHoardFeatureView`. Extends `AbstractRelicVault`.
- `EventStoreDragonHoard.java` - event store over `DragonHoardEventView`. Extends `AbstractEventRepository`. Also provides audit queries and time-series charts.
