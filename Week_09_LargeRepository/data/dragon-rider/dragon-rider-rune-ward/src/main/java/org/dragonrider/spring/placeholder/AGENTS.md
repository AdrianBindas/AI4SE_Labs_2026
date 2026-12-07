# placeholder

Replaces `@dragonriderProperty{...}` placeholders in Spring bean definitions with DRAGONRIDER property values.

## Files

- `DragonRiderPropertiesPlaceHolderConfigurer.java` - `BeanFactoryPostProcessor`. Walks the bean definitions and applies the replacement using a `DragonRider` instance.
- `PropertiesPlaceHolderBeanDefinitionVisitor.java` - `BeanDefinitionVisitor` that does the string replacement inside a bean definition.
- `package-info.java` - package Javadoc.

## Notes

- Created by the `property-placeholder` tag in the `namespace` package.
- Tests are in `src/test/java/org/dragonrider/placeholder`.
