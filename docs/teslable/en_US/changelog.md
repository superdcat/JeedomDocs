# Changelog plugin Tesla BLE

>**IMPORTANT**
>
>If there is no information about an update, it means that update only concerns documentation, translation or text changes.

# 12/21/2026

- **0.69 — Added: more functions with the official proxy**: with wimaha 2.4.0 or later, temperature setpoints, trunks, charge scheduling and driving information work without the fork's proxy
- **0.69 — Fix: adding a vehicle**: adding or saving a vehicle no longer fails with the error "Unknown column 'positionsCommandes'"
- **0.69 — Added: unavailable actions flagged**: the Commands tab uses a badge to show the actions your proxy does not support and those that require an Owner key
- **0.69 — Added: news and help within reach**: each new version is announced in the Jeedom message center, and the equipment page gives access to the documentation and to supporting the author
- **0.69 — Fix: security**: a vehicle name containing HTML code can no longer be executed in the vehicle list, and the plugin's lock files are better protected
- **0.69 — Change: simpler documentation**: it follows a single installation path, answers the first questions, specifies which functions are available depending on the proxy and recommends a refresh every 5 minutes
- **0.69 — Change: license**: the plugin is now published under the GPL v3 or later license

# 12/15/2026

- **0.68 — Fix: installation security**: the plugin_info/configuration.txt file, a working copy of the configuration page, is no longer shipped and is removed from existing installations
- **0.68 — Change: beta and stable versions**: each stable version (numbered X.Y) is preceded by beta versions (X.Y.n), detailed in a separate beta changelog
