# service (tests)

Flipping tests on `@Service` and `@Repository` beans. The interfaces carry `@Flip` with feature `language-french`.

## Files

- `FlippingServiceStereotype.java` - interface with `@Flip(name = "language-french", alterBean = "whole.french.service")`.
- `FlippingServiceEnglish.java` and `FlippingServiceFrench.java` - `@Service` beans `whole.english.service` and `whole.french.service`.
- `FlippingServiceTest.java` - Spring test. Loads `applicationContext-dragonrider-runeward-test.xml`, which is not in this module.
- `FlippingRepositoryStereotype.java` - `@Flip` interface with `alterBean = "whole.french.repo"`.
- `FlippingRepositoryEnglish.java` and `FlippingRepositoryFrench.java` - `@Repository` beans `whole.english.repo` and `whole.french.repo`.
- `FlippingRepositoryTest.java` - Spring test for the repository pair. Uses the same context file as above.
- `package-info.java` - package Javadoc placeholder.
