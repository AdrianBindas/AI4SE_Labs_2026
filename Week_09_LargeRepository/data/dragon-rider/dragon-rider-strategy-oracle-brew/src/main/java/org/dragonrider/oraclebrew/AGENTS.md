# oraclebrew

A `ToggleDoctrine` that decides feature state with Drools rules. The Javadoc calls the engine OracleBrew. The dependencies are `org.drools`.

## Files

- `DragonRiderOracleBrewToggleDoctrine.java` - the doctrine. Takes a rule base name (`basename` init param) or a comma-separated list of DRL files (`ruleFiles`). Throws `IllegalArgumentException` if neither is given. `evaluate` returns the `toggled` value that the rules set on the request.
- `DragonRiderOracleBrewService.java` - singleton that builds the Drools `KieSession`. The first doctrine to initialize creates it. Later initialization calls do not rebuild it.
- `DragonRiderOracleBrewRequest.java` - the fact inserted into the session. Holds the feature name, the `RelicVault`, the `ToggleContext`, and the `toggled` and `evaluated` flags that rules update.
- `package-info.java` - package Javadoc.

Rules read the store through the global `store`, which the service sets for each evaluation.
