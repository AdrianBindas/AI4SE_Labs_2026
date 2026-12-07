# audit

Audit trail for feature and property changes. Each change becomes an `Event`. Events are published asynchronously and stored in an event repository.

## Files

- `Event.java` - audit record for one feature or property action.
- `EventBuilder.java` - builds `Event` objects.
- `EventConstants.java` - action names, such as `connect` and `toggle-on`.
- `EventPublisher.java` - default publisher. It hands events to a worker thread pool.
- `EventWorker.java` - saves one event into an `EventRepository`.
- `EventRejectedExecutionHandler.java` - handles events the publisher cannot queue.
- `PublisherThreadFactory.java` - creates the publisher threads and names them.
- `EventQueryDefinition.java` - query parameters for reading events.
- `EventSeries.java` - ordered set of events.
- `MutableHitCount.java` - counter used when computing hit counts.
- `package-info.java` - package Javadoc.

## Subfolders

- [chart/](chart/AGENTS.md) - chart beans (bar, pie, time series) built from audit data
- [proxy/](proxy/AGENTS.md) - store proxies that record an audit event for each operation
- [repository/](repository/AGENTS.md) - `EventRepository` interface, in-memory and JDBC implementations
