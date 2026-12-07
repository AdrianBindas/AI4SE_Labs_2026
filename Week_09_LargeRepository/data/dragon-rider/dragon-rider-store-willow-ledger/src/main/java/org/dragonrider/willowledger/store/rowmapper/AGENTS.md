# store/rowmapper

Spring `RowMapper` classes that turn JDBC result rows into DragonRider objects. The stores use them with `JdbcTemplate`.

## Files

- `CustomPropertyRowMapper.java` - maps a row to a `Property`. Delegates to `JdbcPropertyMapper`.
- `EventRowMapper.java` - maps a row to an `Event`. Delegates to `JdbcEventMapper`.
- `FeatureRowMapper.java` - maps a row to a `Feature`, including its toggle strategy. The strategy is rebuilt from the stored strategy name and parameters (`MappingUtil`).
- `HitCountRowMapper.java` - maps a row to a `HitCountDto`. The column to read is passed to the constructor.
- `RoleRowMapper.java` - not a per-row mapper in the usual sense. It collects feature-to-role pairs into a map in `getRoles()` while the result set is read.
- `package-info.java` - package Javadoc only.
