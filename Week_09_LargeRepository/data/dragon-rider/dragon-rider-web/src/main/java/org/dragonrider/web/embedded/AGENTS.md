# Embedded console

The embedded console. It is a servlet that serves a feature management page and monitoring page for an application.

## Files

- `ConsoleConstants.java` - constants for the embedded console: operation names, template and resource file names, and model keys.
- `ConsoleOperations.java` - applies changes sent from the console. Covers create, update and delete for features and properties, plus import and export.
- `ConsoleRenderer.java` - builds the console HTML. Renders pages, message boxes, property editors and resources.
- `HeraldServlet.java` - servlet entry point. Handles `GET` (page and resource requests) and `POST` (operations).
- `package-info.java` - package description.

## Notes

- The console uses the same feature model and runtime as the rest of the module.
- Templates and resources are read from the classpath. See `src/main/resources`.
