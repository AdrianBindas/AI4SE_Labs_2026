# util

Operating system detection for the console output.

## Files

- `OSSupported.java` - enum of supported operating systems, with a display name.
- `OSUtil.java` - detects the current OS from the `os.name` system property (`getCurrentOS()`).
- `package-info.java` - package declaration.

## Notes

- `AnsiTerminal` uses `OSUtil` to decide how to print styled text.
