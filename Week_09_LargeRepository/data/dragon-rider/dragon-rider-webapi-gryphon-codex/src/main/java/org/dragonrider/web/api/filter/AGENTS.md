# filter

Jersey request filters and listeners for API key checks and request logging.

## Files

- `ApiKey.java` - API key value object: user id, key value and expiration time. It does not authenticate or authorize by itself.
- `ApiKeyValidatorFilter.java` - request filter that reads the `X-DRAGONRIDER-APIKEY` header. It returns 401 when the header is missing, the key is unknown or the key has expired. Keys are held in a static map, set through the constructor or `setValidApiKeysMap`. Not registered by `DragonRiderApiApplicationGryphonCodex`.
- `JerseyApplicationEventListener.java` - logs application initialisation events.
- `JerseyRequestEventListener.java` - logs each request. Logs the exception for failed requests.
- `package-info.java` - package declaration only.
