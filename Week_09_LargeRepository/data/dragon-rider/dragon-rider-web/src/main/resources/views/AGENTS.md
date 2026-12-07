# Thymeleaf views

Thymeleaf templates for the web console. `ClassLoaderTemplateResolver` loads them. The resolver adds the `views/view-` prefix and the `.html` suffix to each view name. For example, the view name `home` loads `views/view-home.html`.

## Pages

- `view-home.html` - home page.
- `view-infos.html` - info page.
- `view-features.html` - feature list.
- `view-featureUsage.html` - feature usage page.
- `view-audit.html` - audit page.
- `view-timeSeries.html` - time series page.
- `view-properties.html` - properties page.
- `view-settings.html` - settings page.
- `view-404.html` - not found page.

## Fragments

- `view-header.html` - `head` fragment. Sets meta tags, the favicon, and the shared CSS and JavaScript includes.
- `view-navbar.html` - `navbar` and `subnavbar` fragments.
- `view-messages.html` - `messagebar` fragment for status messages.
- `view-modal-home.html` - modals for schema creation and cache clearing.
- `view-modal-features.html` - modals for feature import and edit.
- `view-modal-properties.html` - modals for property creation and deletion.
