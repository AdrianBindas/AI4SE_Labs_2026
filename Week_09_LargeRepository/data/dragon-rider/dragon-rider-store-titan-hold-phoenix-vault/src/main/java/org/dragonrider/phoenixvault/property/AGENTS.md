# phoenixvault/property

Property store on Amazon DynamoDB. It implements `PropertyStore` for `Property` objects.

## Files

- `PropertyStorePhoenixVault.java` - public entry point. Extends `AbstractPropertyStore`. Constructors without a client use `AmazonDynamoDBClientBuilder.defaultClient()`. Table setup is described in the class Javadoc.
- `PropertyPhoenixVaultClient.java` - package-private DynamoDB client for properties. The table key is `name`.
- `PropertyPhoenixVaultMapper.java` - converts a `Property` to a DynamoDB `Item` and back, using `PropertyFactory` to rebuild the property. Fixed values are stored as a string set.
