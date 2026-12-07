# mapper

Interfaces that map Java beans to and from storage objects.

## Files

- `Mapper.java` - generic interface. `JAVA_OBJ` is the bean type and `STORE_OBJ` is the storage type.
- `FeatureMapper.java` - `Mapper` for `Feature`.
- `PropertyMapper.java` - `Mapper` for `Property`.
- `EventMapper.java` - `Mapper` for `Event`.
- `package-info.java` - package Javadoc.

The JDBC and key-value stores implement these interfaces. Look in `store/` and `property/store/`.
