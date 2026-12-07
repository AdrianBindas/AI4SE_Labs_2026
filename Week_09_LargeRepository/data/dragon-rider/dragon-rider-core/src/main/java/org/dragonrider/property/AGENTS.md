# property

Property types. A property is a typed value with a name, such as a number, a date or a list of strings. `Property<T>` is the base class. Each Java type has its own subclass.

## Files

- `Property.java` - abstract base class for all properties.
- `BasePropertyBean.java` - bean with name, description, type, value and fixed values. It is the base of `PropertyJsonBean`.
- `EstateScroll.java` - string property. It is the default property type.
- `PropertyBigDecimal.java`, `PropertyBigInteger.java`, `PropertyByte.java`, `PropertyDouble.java`, `PropertyFloat.java`, `PropertyInt.java`, `PropertyLong.java`, `PropertyShort.java` - numeric properties.
- `PropertyBoolean.java` - boolean property.
- `PropertyCalendar.java`, `PropertyDate.java`, `PropertyInstant.java`, `PropertyLocalDateTime.java` - date and time properties.
- `PropertyClass.java` - property whose value is a Java `Class`.
- `PropertyLogLevel.java` - property whose value is a log level.
- `package-info.java` - package Javadoc.

## Subfolders

- [multi/](multi/AGENTS.md) - base classes for list, set, map and collection properties
- [store/](store/AGENTS.md) - `PropertyStore` interface, in-memory and JDBC stores
- [util/](util/AGENTS.md) - `PropertyFactory` and the JSON bean for properties
