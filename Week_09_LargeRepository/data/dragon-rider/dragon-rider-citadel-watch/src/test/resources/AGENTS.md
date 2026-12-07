# resources (tests)

Spring and feature configuration for the MBean tests.

## Files

- `applicationContext-dragon-rider-citadel-watch-test.xml` - Spring context. It sets up an `MBeanExporter` with annotation-based naming and a `DragonRider` bean. `DRAGONRIDERMBeanTest` loads it under a different name (`applicationContext-dragonrider-citadelwatch-test.xml`), so check the name before relying on it.
- `test-dragon-rider-citadel-watch.xml` - three features for the tests: one enabled, one disabled, and one disabled with roles `ROLE_USER` and `ROLE_ADMIN`.

See also: [test/](../AGENTS.md).
