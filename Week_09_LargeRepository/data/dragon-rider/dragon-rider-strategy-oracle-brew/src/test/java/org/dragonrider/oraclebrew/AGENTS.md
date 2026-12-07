# oraclebrew tests

Four tests. Each checks that feature `f1` is toggled on. They differ in how the rules are loaded.

## Files

- `DragonRiderOracleBrewDRLFilesProgrammatic.java` - DRL file set in code.
- `DragonRiderOracleBrewDRLFilesXml.java` - DRL file set in an XML configuration.
- `DragonRiderOracleBrewKBaseProgrammatic.java` - rule base name set in code.
- `DragonRiderOracleBrewKBaseXml.java` - rule base name set in an XML configuration.

## Notes

- The class names do not end in `Test`. Default Surefire patterns may skip them. Use `-Dtest=<ClassName>` to run them.
- Several names here do not match the resource files. The DRL file is `dragonriderOracleBrewSample.drl` in code but `dragon-riderOracleBrewSample.drl` on disk.
