# org.dragonrider.knotweaver

Shared definitions for the KnotWeaver (Neo4j) store: node labels, relationship types, and Cypher strings.

## Subfolders

- [mapper/](mapper/AGENTS.md) - converts Neo4j nodes into `Feature` and `Property` objects
- [store/](store/AGENTS.md) - `RelicVault` and `PropertyStore` implementations on Neo4j

## Files

- `DragonRiderKnotWeaverConstants.java` - attribute names (`uid`, `enable`, `roles`, `value`, ...) and Cypher query strings.
- `DragonRiderKnotWeaverLabels.java` - enum of node labels: feature, feature group, property, feature-property, and flipping strategy.
- `DragonRiderKnotWeaverRelationShips.java` - enum of relationship types: `MEMBER_OF`, `PROPERTY_OF`, `STRATEGY_OF`.
- `package-info.java` - package description.
