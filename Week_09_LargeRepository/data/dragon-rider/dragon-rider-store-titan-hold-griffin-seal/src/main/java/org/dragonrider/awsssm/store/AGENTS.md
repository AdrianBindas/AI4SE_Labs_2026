# awsssm.store

Property store that keeps DragonRider properties in the AWS Systems Manager Parameter Store.

## Files

- `PropertyStoreTitanHoldGRIFFINSEAL.java` - `PropertyStore` implementation. Each property is one parameter named `<path>/<property name>`. The path must start with `/` and must not end with `/`. The one-argument constructor uses the default AWS client; the two-argument constructor takes a client. Also loads properties from an XML file.

## Notes

- Needs AWS credentials and a region at runtime.
- See the module `AGENTS.md` for build and test commands.
