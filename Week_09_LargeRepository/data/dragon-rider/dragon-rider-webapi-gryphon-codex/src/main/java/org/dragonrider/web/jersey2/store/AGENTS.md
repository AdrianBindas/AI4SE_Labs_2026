# store

Client-side store implementations. Each one talks to a running Web API over HTTP, so the local application can use a remote store.

## Files

- `PropertyStoreHttp.java` - property store that calls the Web API's property store resources. Extends `AbstractPropertyStore` from the core module.
- `RelicVaultHttp.java` - feature store (relic vault) that calls the Web API's store resources. Extends `AbstractRelicVault`. Constructors take the root API URL, optionally with an API key or a user name and password.

Both classes build their Jersey client with `ClientHttpUtils`.
