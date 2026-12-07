# Console helpers

Helpers for the embedded console. They load messages and images that the console pages use.

## Files

- `CustomMessageResolver.java` - resolves console messages from the embedded `dragon-rider-messages` bundles.
- `ImageProvider.java` - singleton that loads images, encodes them as base64 and caches them.

## Notes

- `ImageProvider` is accessed through `getInstance()`.
