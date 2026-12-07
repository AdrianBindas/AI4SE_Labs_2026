# runeward

Feature flipping through Spring AOP. A method or type annotated with `@Flip` is routed to an alternate bean or class when its feature is switched on.

## Files

- `Flip.java` - annotation. `name` is the feature id. Optional attributes: `alterBean`, `alterClazz`, `toggledoctrine`, `flippingInitParams`, `contextLocation`. Works on methods and types.
- `FeatureAdvisor.java` - AOP `MethodInterceptor` (`ff.advisor` bean). Reads `@Flip`, checks the feature through the `DragonRider` bean, and calls the alternate implementation when needed.
- `FeatureAutoProxy.java` - `AbstractAutoProxyCreator` (`ff.autoproxy` bean). Creates proxies for beans whose interfaces or classes carry `@Flip`, and attaches `FeatureAdvisor`.
- `ContextLocation.java` - enum for where the flipping context comes from: `NONE`, `PARAMETER` (first `ToggleContext` argument) or `DRAGONRIDER` (current context of the `DragonRider` instance).
- `package-info.java` - package Javadoc.

## Notes

- `FeatureAdvisor` and `FeatureAutoProxy` need a `DragonRider` bean in the Spring context.
- Tests that use this package are in `src/test/java/org/dragonrider/runeward`.
