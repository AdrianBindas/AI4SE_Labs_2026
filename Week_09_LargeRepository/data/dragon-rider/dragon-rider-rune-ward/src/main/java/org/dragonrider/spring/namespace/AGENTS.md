# namespace

Custom Spring XML namespace for the DRAGONRIDER setup tags.

## Files

- `DragonRiderNameSpaceHandler.java` - registers the parsers for the `dragonrider` and `property-placeholder` tags.
- `DragonRiderBeanDefinitionParser.java` - parses the `dragonrider` tag and creates the `DragonRider` bean.
- `DRAGONRIDERPlaceHolderBeanDefinitionParser.java` - parses the `property-placeholder` tag and creates the placeholder configurer.
- `DragonRiderNameSpaceConstants.java` - tag names, attribute names and bean ids used by the parsers.
- `package-info.java` - package Javadoc.

## Notes

- The namespace is wired in `src/main/resources/META-INF/spring.handlers`.
- `DragonRiderNameSpaceConstants` sets the tag name to `dragonrider`. The schema in `src/main/resources/springns-tags-1.4.xsd` defines `dragon-rider`. The two names differ. I did not confirm which one Spring matches.
