# audit/repository

Storage for audit `Event` objects.

## Files

- `EventRepository.java` - interface for saving and querying events.
- `AbstractEventRepository.java` - base class with shared logic and custom serialization.
- `InMemoryEventRepository.java` - keeps a limited number of events in memory.
- `SettlementLedger.java` - JDBC-backed event repository that writes to the audit table.
- `package-info.java` - package Javadoc.

The `SettlementLedger` class Javadoc is a copy of the in-memory class Javadoc. The code uses JDBC.
