# ansi

ANSI escape code helpers for colored and styled console output.

## Files

- `AnsiConstants.java` - interface with the raw ANSI escape sequences.
- `AnsiForegroundColor.java` - enum of text color codes.
- `AnsiBackGroundColor.java` - enum of background color codes.
- `AnsiTextAttribute.java` - enum of text style codes.
- `AnsiTerminal.java` - static print and log helpers (`white`, `red`, `logInfo`, `logWarn`, `logError`, ...). `print` picks the output style for the current OS through `OSUtil`.
- `package-info.java` - package declaration.

## Notes

- `AnsiTerminal` implements `AnsiConstants`, so the escape codes are available without a prefix.
- Callers in the parent package use the static helpers only. They do not create `AnsiTerminal` instances.
