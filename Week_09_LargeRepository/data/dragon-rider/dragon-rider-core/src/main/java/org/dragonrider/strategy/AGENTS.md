# strategy

Flipping strategies (`ToggleDoctrine` implementations). Each strategy decides whether a feature is flipped. Strategies can filter by client or server host name, by percentage, or by time.

## Files

- `RevolvingDoctrine.java` - abstract base class with shared helpers.
- `ClientFilterStrategy.java` - base class that checks the client host name against a list.
- `WhiteListStrategy.java` - flips only for hosts in the list.
- `BlackListStrategy.java` - does not flip for hosts in the list.
- `ServerFilterStrategy.java` - checks the server host name against a list.
- `PonderationStrategy.java` - flips at random, with a weight between 0 and 1.
- `DarkLaunchStrategy.java` - extends `PonderationStrategy`. It enables a new feature for a subset of requests, so its overhead can be measured.
- `package-info.java` - package Javadoc.

## Subfolders

- [el/](el/AGENTS.md) - expression strategy that evaluates boolean expressions such as `(A|B) & !C`
- [time/](time/AGENTS.md) - strategies based on release date and office hours
