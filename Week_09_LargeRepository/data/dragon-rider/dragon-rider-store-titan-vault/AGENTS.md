# dragon-rider-store-titan-vault

Backend store for DragonRider that keeps features and properties in Couchbase buckets. The module README says the event store is not implemented. Only a view query helper exists.

## Maven

- Coordinates: `org.dragon-rider:dragon-rider-store-titan-vault:1.8.3` (version inherited from the parent), packaging `jar`.
- Parent: `dragon-rider-parent` 1.8.3, from the repository root `pom.xml`.
- Java source and target: 1.8.

## Dependencies

- Compile: `dragon-rider-core`, `dragon-rider-utils-json`, `com.couchbase.client:java-client` 2.5.2, `jcl-over-slf4j`, `logback-classic`.
- Test: `dragon-rider-test`, `junit`.

## Build and test

Run from the repository root (`data/dragon-rider`):

    mvn -pl dragon-rider-store-titan-vault test

Add `-am` to also build the modules this one depends on.

Both test classes are annotated `@Ignore`, so no tests run. They need a Couchbase server on 127.0.0.1 with the buckets set up.

## Setup

- Create the buckets `dragonriderFeatures` and `dragonriderProperties` (the defaults). `TitanVaultConstants` also defines `dragonriderAudit`.
- Create a primary index on each bucket. See the [module README](README.md).

## Usage

Create a `TitanVaultConnection`, then pass it to `RelicVaultTitanVault` and `PropertyStoreTitanVault`. The README has a full example. Do not copy the credentials from it.

## Packages

- `org.dragonrider.titanvault` - `TitanVaultConnection` and `TitanVaultConstants`.
- `org.dragonrider.titanvault.mapper` - converts objects to and from Couchbase documents.
- `org.dragonrider.titanvault.store` - the property and feature stores.

## Subfolders

- [src/](src/AGENTS.md) - main sources and tests.

## Notes

- The README example uses version `1.6.6-SNAPSHOT`. The pom uses 1.8.3.
- Some test resource names do not match the names used in the tests. See [src/test/resources/](src/test/resources/AGENTS.md).
