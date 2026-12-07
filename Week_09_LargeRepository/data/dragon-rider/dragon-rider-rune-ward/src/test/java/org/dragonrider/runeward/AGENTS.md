# runeward (tests)

Core feature flipping tests: `@Flip` on a bean method or type, with and without the CGLIB profile.

## Files

- `FeatureAdvisorTest.java` - Spring test for `FeatureAdvisor`. Loads `applicationContext-dragonrider-runeward-test.xml`, which is not in this module.
- `FeatureAdvisorBisTest.java` - defines a nested static class named `ContextConfiguration` and one test, `testInvalid`. That test is `@Ignore`d.

## Subfolders

- [cglib/](cglib/AGENTS.md) - tests with CGLIB proxies under the `cglib` profile
- [tag/](tag/AGENTS.md) - tests for the `dragonrider` XML tag and the autowiring post processor
- [test/](test/AGENTS.md) - fixture services for each flipping case
