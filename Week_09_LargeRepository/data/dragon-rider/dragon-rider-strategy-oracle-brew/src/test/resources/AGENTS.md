# test resources

Rule files and configuration for the oracle-brew tests.

## Files

- `dragon-rider-drl.xml` - feature `f1` with a strategy that loads the DRL file through the `ruleFiles` param.
- `dragon-rider-kbase.xml` - feature `f1` with a strategy that uses the `basename` param.
- `dragon-riderOracleBrewSample.drl` - Drools rule for feature `f1`. Sets `toggled` to true.

## Subfolders

- [META-INF/](META-INF/AGENTS.md) - Drools `kmodule.xml`.

## Notes

- Both XML files name the strategy class `org.dragon-rider.oracle-brew.DragonRiderOracleBrewToggleDoctrine`. The Java package is `org.dragonrider.oraclebrew`.
- The DRL file's package and import lines use the same hyphenated names.
- The XML files are named `dragon-rider-*.xml`, but the tests load `dragonrider-*.xml`.
