# dragon-rider-strategy-oracle-brew

Feature toggle strategy that decides a feature's state by running Drools rules. The Javadoc calls the engine OracleBrew. The dependencies are `org.drools`.

## Maven

- Coordinates: `org.dragon-rider:dragon-rider-strategy-oracle-brew:1.8.3` (version inherited from the parent), packaging `jar`.
- Parent: `dragon-rider-parent` 1.8.3, from the repository root `pom.xml`.
- Compiler source and target: 1.8.

## Dependencies

- Compile: `dragon-rider-core`, `drools-core` and `drools-compiler` 6.3.0.Final.
- Test: `junit`.

## Build and test

Run from the repository root (`data/dragon-rider`):

    mvn -pl dragon-rider-strategy-oracle-brew test

Add `-am` to also build the modules this one depends on.

The four test classes do not end in `Test`, so the default Surefire patterns may skip them. To run one, add `-Dtest=<ClassName>`.

## Usage

The strategy is set on a feature with a `flipstrategy` element in the DragonRider XML. Its params are `basename` (a Drools rule base name) or `ruleFiles` (comma-separated DRL files). The test resources show both forms.

## Packages

- `org.dragonrider.oraclebrew` - the toggle doctrine, its singleton Drools service and the request fact.

## Subfolders

- [src/](src/AGENTS.md) - main sources, tests and rule files.

## Notes

- Some class and file names in the test resources do not match the Java sources. See [src/test/resources/](src/test/resources/AGENTS.md).
