# src/test/resources

Fixtures for the tests: XML feature and property files, SQL scripts and logging setup.

## Files

- `applicationContext.xml` - Spring context that wires an in-memory vault, the cache, `DragonRider` and the security manager. Its bean class names use `org.dragon-rider`, with a hyphen. This does not match the `org.dragonrider` packages. Not checked whether any test loads the file.
- `dragon-rider.xml` - sample feature and property configuration.
- `dragon-rider-parser-*.xml` - inputs for the XML parser tests.
- `test-feature-ko1.xml` to `test-feature-ko7.xml` - feature files named "ko". The name suggests invalid input. Not checked in each test.
- `test-featureXmlParserTest-*`, `test-property1.xml` to `test-property5.xml` - inputs for feature and property tests. Files with `ko` in the name are probably negative cases.
- `test-*Strategy*.xml`, `test-expressionFlipStategy-ok.xml`, `test-strategy-officehour.xml` - feature files that use a specific strategy.
- `ff-store.sql`, `ff-invalidstore.sql`, `ddl-prefix-schema.sql`, `ddl-prefix-data.sql`, `named-schema-ddl.sql`, `schemanamed-ff-store.sql` - schemas and test data for JDBC stores. Table names differ between files to test prefixes and named schemas.
- `logback.xml` - test logging. Console output. Spring logs at WARN.
