# src/main/resources

XML schemas for the configuration format and SQL scripts for the default tables.

## Files

- `dragon-rider-1.2.0.xsd`, `dragon-rider-1.3.0.xsd`, `dragon-rider-1.4.0.xsd`, `dragon-rider-1.5.xsd`, `dragon-rider-1.6.xsd` - XML schema for each version of the feature and property file format. The target namespace is `http://www.dragon-rider.org/schema/dragon-rider`. No class in `src/main/java` loads these files.
- `schema-ddl.sql` - creates the tables: features, roles, properties, custom properties and audit.
- `schema-ddl-db2.sql` - same tables for DB2, in the `CONFIGURATION` schema.
- `schema-drop.sql` - drops the tables.
