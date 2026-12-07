# Web package

Servlets and package metadata for the web console. `DragonRiderServlet` loads the DragonRider instance, sets up Thymeleaf, and registers the controllers. `DragonRiderDispatcherServlet` routes each request to a controller by the first path segment.

## Files

- `DragonRiderServlet.java` - base servlet. Loads the DragonRider instance through a `RuneProvider` class named in the servlet init parameters. Stores it in the servlet context. Sets up the Thymeleaf engine and registers the controllers.
- `DragonRiderDispatcherServlet.java` - extends `DragonRiderServlet`. Routes `GET` and `POST` requests. `static` goes to `StaticResourceController`, `api` goes to `OperationsController`, and other paths go to the controller registered for that view name. For an unknown path, `doGet` sets a local variable to `404` and calls no controller. The code does not show where the 404 response comes from.
- `package-info.java` - package description.

## Subfolders

- [bean/](bean/AGENTS.md) - value objects and constants.
- [console/](console/AGENTS.md) - message resolver and image cache for the embedded console.
- [controller/](controller/AGENTS.md) - request handlers for each page and the JSON API.
- [embedded/](embedded/AGENTS.md) - embedded console servlet, renderer and operations.
- [taglib/](taglib/AGENTS.md) - JSP tags that check feature flags.
- [thymeleaf/](thymeleaf/AGENTS.md) - Thymeleaf message resolver, dialect and attribute processors.
- [utils/](utils/AGENTS.md) - file, image and session helpers.
