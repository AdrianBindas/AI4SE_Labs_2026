# property/store

Stores that save and read properties.

## Files

- `PropertyStore.java` - CRUD interface for properties.
- `AbstractPropertyStore.java` - base class for property stores.
- `InMemoryPropertyStore.java` - keeps properties in memory.
- `EstateLedger.java` - JDBC-backed property store.
- `JdbcPropertyMapper.java` - converts a JDBC `ResultSet` row into an `EstateScroll`.
- `package-info.java` - package Javadoc.

Property values are created with `PropertyFactory` in `property/util/`.
