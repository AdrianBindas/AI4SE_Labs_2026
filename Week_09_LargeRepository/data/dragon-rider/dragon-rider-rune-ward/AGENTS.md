# dragon-rider-rune-ward

Feature flipping for Spring applications. The `@Flip` annotation switches a bean method or type to an alternate bean or class when its DRAGONRIDER feature is enabled. The module also adds an XML namespace, annotation-based injection of features and properties, and placeholder substitution in Spring XML.

## Coordinates

- groupId `org.dragon-rider`, artifactId `dragon-rider-rune-ward`, packaging `jar`
- Parent: `dragon-rider-parent` 1.8.3

## Main dependencies

- `dragon-rider-core` (compile)
- `spring-context`, `slf4j-api` (compile)
- `spring-test`, `spring-aspects`, `dragon-rider-test` (test scope)

## Build and test

- Build and test from the parent folder that holds the aggregator `pom.xml`:
  `mvn -pl dragon-rider-rune-ward -am test`
- The pom sets `license.licenseResolver` to `../src/license`. The module has no profiles.
- `.gitignore` excludes `/target/`.

## Packages

- `org.dragonrider.runeward` - `@Flip`, `FeatureAdvisor`, `FeatureAutoProxy`, `ContextLocation`
- `org.dragonrider.spring.autowire` - `@DRAGONRIDERFeature`, `@DRAGONRIDERProperty` and their post processor
- `org.dragonrider.spring.namespace` - XML namespace handler and parsers
- `org.dragonrider.spring.placeholder` - `@dragonriderProperty{...}` substitution

## Known issues

- Several test classes load Spring contexts whose file names do not exist in `src/test/resources`. The tests were not run.
- `spring.handlers` and the XML fixtures use `org.dragon-rider` in class names. The Java package is `org.dragonrider`.
- The XSD defines `dragon-rider`, while the parser constant is `dragonrider`.

## Subfolders

- [src/](src/AGENTS.md) - main sources, Spring resources and tests
