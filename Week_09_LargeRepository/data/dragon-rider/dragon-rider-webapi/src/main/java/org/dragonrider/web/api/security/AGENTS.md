# security

Security context classes for the Web API. The Jersey security filters that build these contexts live in the `dragon-rider-webapi-gryphon-codex` module.

## Files

- `DragonRiderSecurityContext.java` - JAX-RS `SecurityContext` with user name, auth scheme (`BASIC` or `APIKEY`) and a set of roles.
- `DRAGONRIDERSecurityContextHolder.java` - thread-local holder for the current security context (`save`, `getSecurityContext`).
- `package-info.java` - package declaration only.
