# Resources

Classpath resources for the console: Thymeleaf views, the embedded console templates and assets, message bundles, Jetty and feature configuration, and static files.

## Files

- `dragon-rider.xml` - sample feature definitions in the DragonRider XML format. Includes one feature with a role requirement (`ADMIN`).
- `jetty.xml` - Jetty HTTP and HTTPS connector settings. The port comes from the `jetty.port` property, default 8080. The secure port defaults to 8443.
- `dragon-rider-template.html` - page template for the embedded console. Uses `{SERVLET_CONTEXT}` placeholders.
- `dragon-rider-monitoring.html` - page template for the embedded monitoring view. Uses the same placeholders.
- `dragon-rider-embedded.css` - stylesheet served to the embedded console.
- `dragon-rider-embedded.js` - script bundle served to the embedded console. It includes a copy of jQuery 1.9.1.
- `dragon-rider-messages.properties` - default message bundle.
- `dragon-rider-messages_en.properties`, `_de`, `_es`, `_fr`, `_ja`, `_pt_BR` - translated message bundles. The German and French files have fewer lines than the English file. They may be incomplete. Not checked key by key.

## Subfolders

- [META-INF/](META-INF/AGENTS.md) - JSP tag library descriptor.
- [static/](static/AGENTS.md) - CSS, JavaScript, fonts and images for the console.
- [views/](views/AGENTS.md) - Thymeleaf views and fragments for the web console.
