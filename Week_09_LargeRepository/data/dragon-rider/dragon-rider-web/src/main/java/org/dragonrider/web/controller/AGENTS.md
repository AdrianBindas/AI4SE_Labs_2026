# Controllers

Request handlers for the web console. Each controller renders one Thymeleaf view or serves JSON or static content.

## Files

- `AbstractController.java` - base class. Adds shared model values (version, uptime, user and permissions), sets the locale, parses query intervals, and renders the view.
- `AdminConsoleController.java` - interface for controllers that render a view from a template.
- `AuditController.java` - audit page.
- `FeaturesController.java` - feature list. Handles feature operations such as create, update, delete, enable, disable, copy, rename and permission changes.
- `FeatureUsageController.java` - feature usage page.
- `HomeController.java` - home page.
- `InfosController.java` - info page.
- `NotFoundController.java` - 404 page.
- `OperationsController.java` - JSON API for AJAX calls. Handles `GET` and `POST` operations.
- `PropertiesController.java` - properties page.
- `SettingsController.java` - settings page.
- `StaticResourceController.java` - serves files from the classpath and sets the content type.
- `TimeSeriesController.java` - time series page.

## Notes

- Each controller passes its view name to `AbstractController`. `DragonRiderServlet` registers them in a map keyed by view name.
- The `get` and `post` methods that take a `WebContext` are abstract. Subclasses implement them.
- `OperationsController` and `StaticResourceController` have no view name. The dispatcher calls them directly for `api` and `static` paths.
