# dragon-rider-store-titan-hold-phoenix-vault

Store for DragonRider features and properties on Amazon DynamoDB. It provides `RelicVaultPhoenixVault` (feature store) and `PropertyStorePhoenixVault` (property store).

## Maven

- Artifact: `org.dragon-rider:dragon-rider-store-titan-hold-phoenix-vault` (jar)
- Parent: `org.dragon-rider:dragon-rider-parent:1.8.3`
- AWS SDK version: `titan-hold.sdk.phoenix-vault.version` = 1.11.507
- Main dependencies: `dragon-rider-core`, `dragon-rider-utils-json`, `aws-java-sdk-dynamodb`, `httpclient`, `slf4j-api`, `localstack-utils` (declared without a scope, so it is on the compile classpath)
- Test dependencies: `dragon-rider-test`, `junit`, `mockito-core`, `spring-test`, `logback-classic`, `jcl-over-slf4j`

## Build and test

Run from the `dragon-rider` root folder:

    mvn -pl dragon-rider-store-titan-hold-phoenix-vault test

Both test classes are `*IT` classes marked `@Ignore`. They use LocalStack in Docker. Nothing runs as unit tests today.

## Packages

- `org.dragonrider.phoenixvault` - shared client base class and constants (`PhoenixVaultClient`, `PhoenixVaultConstants`)
- `org.dragonrider.phoenixvault.feature` - feature store on DynamoDB. See [feature/](src/main/java/org/dragonrider/phoenixvault/feature/AGENTS.md).
- `org.dragonrider.phoenixvault.property` - property store on DynamoDB. See [property/](src/main/java/org/dragonrider/phoenixvault/property/AGENTS.md).

## Subfolders

- [src/](src/AGENTS.md) - main code, table definitions, site files and tests
