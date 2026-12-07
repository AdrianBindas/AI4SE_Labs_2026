# src/main/config

DynamoDB table definitions in the `CreateTable` JSON format. They are examples for creating the tables by hand.

## Files

- `create-feature-phoenix-vault-table.json` - table, key and index definition for the feature table. The table name is `dragonridergonriderfeatures`.
- `create-property-phoenix-vault-table.json` - table and key definition for the property table, with provisioned throughput.

The Javadoc of `RelicVaultPhoenixVault` and `PropertyStorePhoenixVault` shows the same content and a `titanhold phoenixvault create-table` command. The Javadoc refers to file names without the hyphen in `phoenix-vault`. The files here use the hyphenated names.
