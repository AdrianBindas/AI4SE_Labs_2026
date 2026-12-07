# heraldhall (tests)

JUnit 4 tests for the command line client and the ANSI helpers.

## Files

- `AbstractCommandLineTest.java` - base class. Creates a `DragonRiderHeraldHallProcessor` before each test and captures `System.out` and `System.err`.
- `TestNotConnected.java` - commands run before `connect`: help, list, invalid input, failed and valid connect.
- `TestConnected.java` - commands run after `connect`. Also checks that the display and options classes have no public constructor.
- `ParserTest.java` - checks the command line parser.
- `AnsiTerminalTest.java` - ANSI helper output, `OSUtil`, and a run of the main loop with simulated input.

## Notes

- The base class loads `dragonrider-heraldhall-config.xml` from the classpath. This name differs from the test resource file (`dragon-rider-herald-hall-config.xml`). Check which one is found before changing either.
- Tests check output with `assertOutputContains`, which looks for substrings.
