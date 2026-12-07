# noalterbean (tests)

Flipping test for a service that is switched by feature, with no `alterBean` set.

## Files

- `SampleService.java` - service interface.
- `SampleServiceFeature.java` - Spring component `dragonrider.runeward.noalterbean` that implements the service.
- `SampleServiceFeatureTest.java` - Spring test. Loads `applicationContext-dragonrider-runeward-test.xml`, which is not in this module.
