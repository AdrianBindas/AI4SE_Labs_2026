# api

Jersey 2 application for the Web API, plus sub-packages for filters, security and client utilities.

## Subfolders

- [filter/](filter/AGENTS.md) - API key check and request event logging.
- [security/](security/AGENTS.md) - authentication and authorization filters.
- [utils/](utils/AGENTS.md) - helpers for building Jersey clients and headers.

## Files

- `DragonRiderApiApplicationGryphonCodex.java` - abstract `ResourceConfig`. Subclasses return an `ApiConfig` from `getWebApiConfiguration()`. The constructor calls `init()`, which binds the `DragonRider` instance, scans the resources package, registers the event listeners and security filters, and adds the Swagger listing. Test subclasses are `SampleDragonRiderJersey2Application` and `SecuredJersey2Application`.
- `package-info.java` - package declaration only.
