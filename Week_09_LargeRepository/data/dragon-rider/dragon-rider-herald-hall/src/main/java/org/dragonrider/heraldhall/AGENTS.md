# heraldhall

Main package of the HERALDHALL command line client. It reads commands from the console and runs them against DRAGONRIDER environments.

## Files

- `MainHeraldHall.java` - entry point. Prints the banner, then loops over console input and passes each line to the processor.
- `DragonRiderHeraldHallProcessor.java` - parses and runs commands. Loads environments from a Spring XML file (`ClassPathXmlApplicationContext`) and keeps them as `DragonRider` beans. Reads the optional `AUTHORIZED_USERS` map for login checks.
- `DragonRiderHeraldHallDisplay.java` - static helpers that print the banner, prompt, help text, environments, features and properties.
- `DragonRiderHeraldHallOptions.java` - builds the option sets for `connect`, `enable`, group, `grant` and property commands.
- `package-info.java` - package Javadoc.

## Command states

- Before `connect`, the client accepts `help`, `list`/`ls`, `connect` and `exit`/`quit`.
- After `connect`, it accepts feature, property, group, grant and audit commands. `quit` returns to the unconnected state.

## Notes

- The processor and options classes import from `org.apache.commons.heraldhall`. The declared `commons-cli` dependency uses `org.apache.commons.cli`. I did not check whether the module compiles.
- `removeFromGroup` calls `processCommandAddGroup`, the same method as `addToGroup`. This looks like a copy error. Not tested.
- `MainHeraldHall` loads `dragonrider-heraldhall-config.xml`. The test resources contain `dragon-rider-herald-hall-config.xml`. I did not confirm which file is used at run time.

## Subfolders

- [ansi/](ansi/AGENTS.md) - ANSI color, style and terminal output helpers
- [util/](util/AGENTS.md) - operating system detection
