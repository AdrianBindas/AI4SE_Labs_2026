# store/kv

Stores built on a key-value backend. The backend is hidden behind `KeyValueDriver`.

## Files

- `KeyValueDriver.java` - interface for the backend. It has methods for key existence, get, put and delete, and for registering feature keys.
- `KeyValueRelicVault.java` - abstract `RelicVault` for key-value backends.
- `KeyValuePropertyStore.java` - `PropertyStore` for key-value backends.
- `KeyValueEventRepository.java` - `EventRepository` for key-value backends.

To add a backend, implement `KeyValueDriver` and extend the matching base classes.
