# Item tooltip refresh — local testing

Approved scope: automatic revision-based item cache refresh and a Refresh Item Tooltips action under Troubleshooting. Preserve installed popup, skip-client-updates, connection settings and creature repair. No tester publication.

Implementation plan: qualify allowlisted cache backup/removal with rollback and path/process guards; track last environment/revision per client; obtain Cloud revision from the existing lightweight channel pointer and Development revision from local config; integrate both Play paths and manual action; run regression tests, packaged self-test, then install locally with backup/readback.

Only itemcache.wdb, itemnamecache.wdb and itemstatcache.wdb in Cache/WDB/<locale> and the known Area 52 realm folders are refreshed. Other caches, WTF and Interface are untouched. Shared cache paths require refresh on every environment switch. A successful refresh records its revision only after all files are backed up and removed. Failed reads do not advance revision; offline launches use the last trusted revision or bundled baseline. The manual button works offline.

Future Cloud item-data releases must set a monotonically increasing integer `item_cache_revision` on the existing Area52-FreePick-Client channels/area52.json pointer after the matching server activation. This is independent of client archive updates. No pointer is published by this local test. Development uses `config/item-cache.json` in the launcher resources: increment `development` after item changes. `cloud` is the initial fallback revision. Revisions do not infer database changes automatically.

Initial use refreshes once. Repeat launches at the same revision preserve cache. Backups remain in the client's launcher state under item-cache-backups; installation rollback restores the previous launcher without touching these backups. Live rendered tooltip acceptance remains user testing.
