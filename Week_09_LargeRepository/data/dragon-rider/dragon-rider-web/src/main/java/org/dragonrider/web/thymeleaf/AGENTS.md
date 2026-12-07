# Thymeleaf integration

Thymeleaf extensions for the web views.

## Files

- `CustomMessageResolver.java` - Thymeleaf message resolver. Reads messages from the `dragonrider-messages` bundles.
- `DRAGONRIDERDialect.java` - Thymeleaf dialect. Registers the attribute processors below.
- `DragonRiderEnableAttrProcessor.java` - attribute processor that shows an element when a feature is enabled.
- `DragonRiderDisableAttrProcessor.java` - attribute processor that shows an element when a feature is disabled.

## Notes

- `DragonRiderServlet` adds only `CustomMessageResolver` to the template engine. The dialect and the processors are not registered in this module.
