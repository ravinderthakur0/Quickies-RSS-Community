# Catalogue format (version 1)

- `catalogue.json`: countries with ISO alpha-2 code, name, counts and relative publisher-index file.
- `countries/<code>/publishers.json`: publisher IDs, display names, feed counts, relative pack paths.
- Each publisher pack: schemaVersion, country, publisher, id, feeds. Each feed has url, outlet, category, city, region, rightsStatus and appImportAllowed. Null means unspecified.
- Paths are relative to repository root. Clients can fetch the index, then the selected country index, then only selected publisher packs. Use HTTPS, validate responses, cache last good configuration, honor user selection, and do not overwrite user-added feeds.
- All seeded links have rightsStatus=unverified and appImportAllowed=false. This is a conservative default, not a claim that the feed is unavailable or unlawful. Only enable app import after documenting applicable permission for the display/monetization model. Do not treat the directory as a license.
- Do not include publisher content, private URLs or credentials. Third-party relay links are not automatically official.
