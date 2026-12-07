# resources (test)

Test configuration for the command line client.

## Files

- `dragon-rider-herald-hall-config.xml` - Spring XML with two DRAGONRIDER environments (`dev`, `int`), an in-memory relic vault and an `AUTHORIZED_USERS` map. The processor reads it with `ClassPathXmlApplicationContext`. Some class names use `org.dragon-rider`, which is not a valid Java package name.
- `dragon-rider-herald-hall-features.xml` - sample feature, feature group and property definitions. The config file passes it as a constructor argument.
- `main.cmd` - Windows launcher. It checks `JAVA_HOME` and `DRAGONRIDER_HOME`, then starts `MainHeraldHall`. Its class name uses `org.dragon-rider.herald-hall`, which does not match the Java package.

## Notes

- The `exec-maven-plugin` in the module `pom.xml` adds this folder to the classpath.
- Credentials are in the configuration file. Do not copy them elsewhere.
