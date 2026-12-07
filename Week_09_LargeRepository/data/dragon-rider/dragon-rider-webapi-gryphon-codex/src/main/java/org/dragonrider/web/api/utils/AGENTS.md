# utils

Static helpers for calling the Web API with the Jersey client.

## Files

- `ClientHttpUtils.java` - builds a configured Jersey `Client` (Jackson providers registered), creates requests with an `Authorization` header, and runs GET, POST and DELETE calls. Also builds the header value for an API key or for a user name and password (HTTP Basic).

Used by the `jersey2/store` clients and by some tests.
