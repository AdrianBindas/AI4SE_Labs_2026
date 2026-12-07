# wholeclass (tests)

Flipping test where `@Flip` sits on the interface, so every method of the type is switched.

## Files

- `WholeClassFlipping.java` - interface annotated with `@Flip(name = "language-french", alterBean = "whole.french")`.
- `WholeClassFlippingEnglish.java` and `WholeClassFlippingFrench.java` - `@Component` beans `whole.english` and `whole.french`.
- `WholeClassFlippingTest.java` - Spring test. Loads `applicationContext-dragonrider-runeward-test.xml`, which is not in this module.
- `package-info.java` - package Javadoc placeholder.
