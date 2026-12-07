# conf

Reads and writes the XML configuration format.

## Files

- `XmlParser.java` - parses XML into features and properties, and exports them back to XML.
- `XmlConfig.java` - bean that holds the result of parsing a configuration file.
- `XmlParserErrorHandler.java` - SAX error handler that reports XML errors during parsing.
- `package-info.java` - package Javadoc.

`DragonRider` uses `XmlParser` for its XML constructors and export methods.
The XML schema files are in `src/main/resources`.
