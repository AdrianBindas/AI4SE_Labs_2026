# autowire

Injects DRAGONRIDER features and properties into Spring beans through annotations.

## Files

- `DRAGONRIDERFeature.java` - field, method, parameter annotation. `value` is the feature name. `required` defaults to true.
- `DRAGONRIDERProperty.java` - same shape as `DRAGONRIDERFeature`, for properties.
- `AutowiredDRAGONRIDERBeanPostProcessor.java` - `BeanPostProcessor` (`dragonrider.autowiringpostprocessor` bean). After a bean is created, it fills annotated fields. A feature field must be a `Feature` or a `boolean`. A property field must be a `Property` subclass.
- `package-info.java` - package Javadoc.

## Notes

- The post processor uses the `DragonRider` bean to read features and properties.
- A missing feature throws `IllegalArgumentException` when `required` is true. When false, it logs a warning and injects nothing.
