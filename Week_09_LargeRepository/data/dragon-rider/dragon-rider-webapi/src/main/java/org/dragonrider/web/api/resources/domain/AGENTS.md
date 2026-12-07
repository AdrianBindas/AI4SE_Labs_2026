# domain

JSON bean classes returned and accepted by the REST resources in the parent `resources` package. Each bean carries Swagger `@ApiModel` and `@ApiModelProperty` annotations and Jackson `@JsonProperty` names. Some beans also use `@JsonInclude(NON_NULL)`.

## Files

- `AuthorizationsManagerApiBean.java` - authorization manager type and its permissions.
- `BarChartApiBean.java` - bar chart: title and series.
- `BarSeriesApiBean.java` - one bar series: label, color, values.
- `CacheApiBean.java` - cache provider and cache store.
- `DragonRiderStatusApiBean.java` - instance status: uptime and configuration flags.
- `EventRepositoryApiBean.java` - event repository type and hit count.
- `FeatureApiBean.java` - one feature: uid, enable flag and related fields.
- `FeatureMonitoringApiBean.java` - monitoring data for one feature.
- `GroupApiBean.java` - group name and its features.
- `GroupDescApiBean.java` - group name and feature uids.
- `PieChartApiBean.java` - pie chart: title and sectors.
- `PieSectorApiBean.java` - one pie sector: label and value.
- `PropertyApiBean.java` - one property: name, description and value.
- `PropertyStoreApiBean.java` - property store type and property count.
- `RelicVaultApiBean.java` - store type and feature count.
- `ToggleDoctrineApiBean.java` - flip strategy: implementation class and init parameters.
- `package-info.java` - package declaration only.
