# dragon-rider-herald-hall

HERALDHALL is an interactive command line client for DRAGONRIDER. It lets an operator connect to an environment and list, enable, disable and group features, grant access, read properties, and toggle audit. The README describes it as a way to reach DRAGONRIDER over SSH on protected hosts.

## Coordinates

- groupId `org.dragon-rider`, artifactId `dragon-rider-herald-hall`
- Version and parent (`dragon-rider-parent` 1.8.3) come from the parent pom.

## Main dependencies

- `dragon-rider-rune-ward` (Spring feature flipping)
- `dragon-rider-store-rune-coffer` (store module; I did not check which classes the code uses)
- `commons-cli`, `commons-lang`
- `jansi` 1.11, `logback-classic`, `jcl-over-slf4j`
- `junit` (test scope)

## Build and run

- Build and test from the parent folder that holds the aggregator `pom.xml`:
  `mvn -pl dragon-rider-herald-hall -am test`
- Run the client with the exec plugin, as the README shows: `mvn clean compile exec:java`. The plugin config sets `mainClass` to `org.dragon-rider.herald-hall.MainHeraldHall`, which is not a valid class name. The real class is `org.dragonrider.heraldhall.MainHeraldHall`. Check this before relying on `exec:java`.
- `src/test/resources/main.cmd` is a Windows launcher. It needs `JAVA_HOME` and `DRAGONRIDER_HOME`.

## Packages

- `org.dragonrider.heraldhall` - entry point, command processor, output helpers and options
- `org.dragonrider.heraldhall.ansi` - ANSI colors, styles and terminal output
- `org.dragonrider.heraldhall.util` - operating system detection

## Known issues

- `org.apache.commons.heraldhall` imports in the main sources do not match the declared `commons-cli` package. The build was not run.
- Some XML files use `org.dragon-rider` in class names. Those names are not valid Java package names.

## Subfolders

- [src/](src/AGENTS.md) - all module sources, tests and license settings
