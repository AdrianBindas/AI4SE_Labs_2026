# main resources

Schema script for the Cassandra keyspace.

## Files

- `ddl-create.-cql.sql` - CQL script. Creates the keyspace and the `features`, `properties` and `audit` tables. The keyspace and table names contain hyphens and are not quoted. CQL does not accept that unquoted, so check the script before running it. Not verified by running it.
