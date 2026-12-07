# test (fixtures)

Service fixtures and Spring tests for feature flipping. Each subfolder covers one flipping case.

## Subfolders

- [context/](context/AGENTS.md) - service with a `ContextLocation`-based strategy
- [exception/](exception/AGENTS.md) - test exception type
- [goodbye/](goodbye/AGENTS.md) - English and French services
- [greeting/](greeting/AGENTS.md) - English and French services with a Spring test
- [limit/](limit/AGENTS.md) - ignored test class for invalid parameters
- [noalterbean/](noalterbean/AGENTS.md) - flipped service with no alternate bean
- [noannotation/](noannotation/AGENTS.md) - flipping configured in XML only
- [service/](service/AGENTS.md) - flipped `@Service` and `@Repository` beans
- [wholeclass/](wholeclass/AGENTS.md) - `@Flip` on the whole interface
