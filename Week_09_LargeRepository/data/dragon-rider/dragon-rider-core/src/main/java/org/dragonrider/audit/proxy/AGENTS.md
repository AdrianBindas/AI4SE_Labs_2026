# audit/proxy

Proxies that wrap a store and record an audit event for each operation.

## Files

- `PropertyStoreAuditProxy.java` - `PropertyStore` wrapper that audits property operations.
- `RelicVaultAuditProxy.java` - `RelicVault` wrapper that audits feature operations.
- `package-info.java` - package Javadoc.

Both proxies delegate to the wrapped store. Audit events are published through `EventPublisher`.
