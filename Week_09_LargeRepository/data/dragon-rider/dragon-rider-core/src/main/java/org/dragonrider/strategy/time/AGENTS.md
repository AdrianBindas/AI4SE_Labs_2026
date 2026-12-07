# strategy/time

Flipping strategies that depend on the current time.

## Files

- `ReleaseDateFlipStrategy.java` - flips the feature once a release date is reached.
- `OfficeHourStrategy.java` - flips the feature only inside configured weekly time slots.
- `HourInterval.java` - a time interval within a day, used by `OfficeHourStrategy`.
- `package-info.java` - package Javadoc.
