# noannotation (tests)

Flipping test where beans and the advisor are declared in XML, not with annotations.

## Files

- `GreetingService2.java` - service interface.
- `GreetingServiceEnglishImpl2.java`, `GreetingServiceFrenchImpl2.java`, `GreetingServiceGermanImpl.java` - plain implementations with no Spring annotations.
- `RuneWardWithoutAnnotationTest.java` - Spring test. Loads `applicationContext-no-annotation.xml`, which declares `FeatureAdvisor` and `FeatureAutoProxy` as beans.
