# dragon-rider-store-titan-hold-griffin-seal

Property store that keeps DragonRider properties in the AWS Systems Manager Parameter Store. The Javadoc calls it the "GRIFFINSEAL Parameter Store". The dependency is `aws-java-sdk-ssm`.

## Maven

- Coordinates: `org.dragon-rider:dragon-rider-store-titan-hold-griffin-seal:1.8.3` (version inherited from the parent), packaging `jar`.
- Parent: `dragon-rider-parent` 1.8.3, from the repository root `pom.xml`.

## Dependencies

- Compile: `dragon-rider-core`, `httpclient`, `aws-java-sdk-ssm` 1.11.505.
- Test: `dragon-rider-test`, `junit`, `mockito-core`, `spring-test`, `logback-classic`, `jcl-over-slf4j`.

## Build and test

Run from the repository root (`data/dragon-rider`):

    mvn -pl dragon-rider-store-titan-hold-griffin-seal test

Add `-am` to also build the modules this one depends on.

Both test classes are annotated `@Ignore`, so no tests run. The integration test needs AWS credentials and a region in the environment.

## Packages

- `org.dragonrider.awsssm.store` - the `PropertyStore` implementation.

## Subfolders

- [src/](src/AGENTS.md) - main sources, test sources and XML test data.

## Notes

- Parameter paths must start with `/` and must not end with `/`.
- Some test resource names do not match the names used in the tests. See [src/test/resources/](src/test/resources/AGENTS.md).
