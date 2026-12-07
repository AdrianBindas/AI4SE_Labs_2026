# citadelwatch

JMX management beans for DragonRider. They expose features to tools such as JConsole through Spring annotations.

## Files

- `DRAGONRIDERMBean.java` - MBean `org.dragonrider.citadelwatch:type=DRAGONRIDER`. It reads feature states and enables or disables features. It also grants and removes roles on a feature. It uses the `DragonRider` bean, which is autowired.
- `RelicVaultMBeanSpring.java` - MBean `org.dragonrider.citadelwatch:type=RelicVaultMBeanSpring`. It implements `RelicVault` and delegates each call to an internal vault. Methods cover features, groups, roles, import and schema creation.
- `RelicVaultMBean.java` - empty class with no members.
- `package-info.java` - package Javadoc: "Provide MBean to work on features through CITADELWATCH."

`DRAGONRIDERMBean` and `RelicVaultMBeanSpring` are Spring `@Component` classes annotated with `@ManagedResource` and `@ManagedOperation`. `RelicVaultMBeanSpring` forwards its calls to a `RelicVault` held in the field `internalStore`.

## Subfolders

- [client/](client/AGENTS.md) - stub clients for remote stores
