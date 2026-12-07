# DragonRider

DragonRider is a Java feature-toggle (feature flipping) framework. Features and properties can be switched on and off at runtime. Access can also be limited to a set of users, for example beta testers.

The repository is one Maven parent POM (`org.dragon-rider:dragon-rider-parent`, version 1.8.3) with 29 modules. The Java target is 1.8 (`.java-version` says 1.8.0.162).

## Module groups

- **Core:** [dragon-rider-core/](dragon-rider-core/AGENTS.md) defines features, properties, flipping strategies, store interfaces, caching, audit events and the XML configuration format. Every other module depends on it.
- **Test helpers:** [dragon-rider-test/](dragon-rider-test/AGENTS.md) holds base classes and mocks that store modules extend to run shared tests.
- **Integrations:**
  - [dragon-rider-rune-ward/](dragon-rider-rune-ward/AGENTS.md): Spring support (`@Flip`, XML namespace, injection).
  - [dragon-rider-security-spring/](dragon-rider-security-spring/AGENTS.md): Spring Security permission checks.
  - [dragon-rider-utils-json/](dragon-rider-utils-json/AGENTS.md): Jackson conversion for features, properties and events.
  - [dragon-rider-strategy-oracle-brew/](dragon-rider-strategy-oracle-brew/AGENTS.md): flipping strategy based on Drools rules.
  - [dragon-rider-citadel-watch/](dragon-rider-citadel-watch/AGENTS.md): JMX management beans.
  - [dragon-rider-herald-hall/](dragon-rider-herald-hall/AGENTS.md): interactive command-line client.
- **Web:**
  - [dragon-rider-web/](dragon-rider-web/AGENTS.md): web administration console.
  - [dragon-rider-webapi/](dragon-rider-webapi/AGENTS.md): JAX-RS resource definitions and JSON beans.
  - [dragon-rider-webapi-gryphon-codex/](dragon-rider-webapi-gryphon-codex/AGENTS.md): Jersey 2 implementation of the Web API.
- **Stores:** each `dragon-rider-store-*` module persists features, properties and/or events in one backend. Module names are code names, so read the module's own AGENTS.md to learn the backend. Examples:
  - [dragon-rider-store-guild-charter/](dragon-rider-store-guild-charter/AGENTS.md): Apache Commons Configuration adapter.
  - [dragon-rider-store-rune-coffer/](dragon-rider-store-rune-coffer/AGENTS.md): JSR 107 (`javax.cache`) store and cache manager. Its variants, [storm-forge](dragon-rider-store-storm-forge/AGENTS.md) and [ember-forge](dragon-rider-store-ember-forge/AGENTS.md), build on it.
  - [dragon-rider-store-willow-ledger/](dragon-rider-store-willow-ledger/AGENTS.md): SQL database through Spring JDBC.
  - [dragon-rider-store-knot-weaver/](dragon-rider-store-knot-weaver/AGENTS.md): Neo4j.
  - [dragon-rider-store-shaman-scroll-v3/](dragon-rider-store-shaman-scroll-v3/AGENTS.md): MongoDB.
  - Other backends include Consul, DynamoDB, Couchbase, Cassandra, HBase, Elasticsearch, Jedis (PhoenixNest), EhCache and AWS Parameter Store. Each has a `dragon-rider-store-*/AGENTS.md`.

## Build and test

- Build everything from the root: `mvn clean install`.
- Build one module and its dependencies: `mvn -pl <module> -am install`.
- The root POM has two test executions: `unit-test` (Surefire, runs in the `test` phase and skips `*IT.java`) and `integration-test` (in the `integration-test` phase).
- Many store integration tests are `@Ignore`d because they need a running backend. Check each module's AGENTS.md before relying on its tests.

## Where to look

- Source for each module sits under `<module>/src/main/java`. Tests are under `<module>/src/test`.
- License templates used by the license plugin are in [src/](src/AGENTS.md).
- Shared Maven settings and versions are in the root `pom.xml`. Module versions follow the parent.
