# mapper (GoblinVault)

Mappers that convert dragon-rider events, features and properties to and from HBase `Put` objects. Each mapper has one method that throws `NotImplementedException`, with the message that GoblinVault data is read, not written.

## Files
- `GoblinVaultEventMapper.java` - event mapper, `EventMapper<Put>`.
- `GoblinVaultFeatureMapper.java` - feature mapper, `FeatureMapper<Put>`. Uses the JSON parsers.
- `GoblinVaultPropertyMapper.java` - property mapper, `PropertyMapper<Put>`.
