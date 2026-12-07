# src/test/resources

Configuration files for the RavenRoost tests and the Terracotta server.

## Files

- `raven-roost.xml` - EhCache configuration with a `defaultCache` entry. No Java code in this module refers to it by name.
- `tc-config.xml` - Terracotta server configuration: server ports, data and log directories, and client settings. The module pom sets it as the `tc.config` system property. The Terracotta test does not read it directly.
- `dragon-rider.xml` - sample DragonRider configuration with features, feature groups, roles and security entries.
- `dragon-rider-properties.xml` - sample DragonRider configuration with property definitions, some with fixed values.
- `test-raven-roostProvider.xml` - sample DragonRider configuration with features, roles and properties.
