# META-INF

Spring registration files for the custom XML namespace.

## Files

- `spring.handlers` - maps the namespace URI `http://www.dragon-rider.org/schema/springns` to `DragonRiderNameSpaceHandler`. The class name uses `org.dragon-rider`. The Java package is `org.dragonrider`. I did not confirm whether Spring loads it.
- `spring.schemas` - maps the schema location for `springns-tags-1.4.xsd` to the schema file in the parent folder.
