# it

Integration tests for the REST resources. They run against a Jersey test container (`JerseyTest`) with the application from `SampleDragonRiderJersey2Application` or `SecuredJersey2Application`.

## Files

- `AbstractWebResourceTestIT.java` - base class. Loads the test feature file and sets up a Jersey client with `ClientHttpUtils`.
- `SecuredJersey2Application.java` - application with security enabled, used by the secured test.
- `DRAGONRIDERResource2TestIT.java` - tests the root `/dragonrider` resource.
- `FeaturesResource2TestIT.java` - tests the features list.
- `FeatureResource2GetTestIT.java` - GET on one feature.
- `FeatureResource2PostTestIT.java` - POST operations on a feature.
- `FeatureResource2PutCreateTestIT.java` - PUT that creates a feature.
- `FeatureResource2PutUpdateAuth1TestIT.java`, `FeatureResource2PutUpdateAuth2TestIT.java` - PUT updates with the auth variants.
- `FeatureResource2PutUpdateGroup1TestIT.java`, `FeatureResource2PutUpdateGroup2TestIT.java` - PUT updates with the group variants.
- `FeatureResource2DeleteTestIT.java` - DELETE on a feature.
- `GroupResourceTestIT.java` - tests the group resource.
- `GroupsResourceGetTestIT.java` - GET on groups.
- `RelicVaultResource2TestIT.java` - tests the store resource.
- `SecuredDRAGONRIDERResourceTestIT.java` - tests the secured application with API keys and roles. One test is `@Ignore`d.

The `*IT` names suggest these run as integration tests. The Surefire configuration in this module's pom does not match these names. The failsafe setup is in the parent pom, which I did not check.
