# phoenixvault/feature

Feature store on Amazon DynamoDB. It implements `RelicVault` for `Feature` objects.

## Files

- `RelicVaultPhoenixVault.java` - public entry point. Implements `RelicVault` and creates the feature store client. Constructors without a client use `AmazonDynamoDBClientBuilder.defaultClient()`. Table setup is described in the class Javadoc.
- `FeaturePhoenixVaultClient.java` - package-private DynamoDB client for features. Puts, reads, lists and deletes items. It also lists the groups of all features. The table key is `featureUid`.
- `FeaturePhoenixVaultMapper.java` - converts a `Feature` to a DynamoDB `Item` and back. It stores the toggle strategy as JSON and the permissions as a string set.
