# Catalogue format (version 1)

- `catalogue.json`: countries with ISO alpha-2 code, name, counts and relative publisher-index file.
- `countries/<code>/publishers.json`: publisher IDs, display names, feed counts, relative pack paths.
- Each publisher pack: schemaVersion, country, publisher, id, feeds. Each feed has url, outlet, category, city, region, rightsStatus and appImportAllowed. Null means unspecified.
- Paths are relative to repository root. Clients can fetch the index, then the selected country index, then only selected publisher packs. Use HTTPS, validate responses, cache last good configuration, honor user selection, and do not overwrite user-added feeds.
- All seeded links have rightsStatus=unverified and appImportAllowed=false. This is a conservative default, not a claim that the feed is unavailable or unlawful. Only enable app import after documenting applicable permission for the display/monetization model. Do not treat the directory as a license.
- Do not include publisher content, private URLs or credentials. Third-party relay links are not automatically official.

## Quickies selection

Run `python3 index_catalogue.py` after changing a publisher or feed. Commit the regenerated indexes with the packs. Each publisher's coverage is an array of [region, city, eligible] triples. An empty region and city mean national coverage. The flag indicates whether at least one feed there permits app import. The app still checks the actual feed permissions on import. An index entry alone never authorizes a feed.

The global [audio catalogue](audio/catalogue.json) uses schemaVersion 1 and a sources array. Each entry has kind (radio, brief or podcast), name, url, rightsStatus and appImportAllowed. Optional country, language, publisher and category describe the source. Both a reviewed status and explicit import permission are required.

The review directory is outside all app indexes. Its 478 news candidates include the 467 low-priority workbook rows and 11 additional country or legacy entries. The audio review file retains metadata for unsuitable or parameter-dependent endpoints. Sensitive parameters and private credentials are excluded. Review origin, reachability, removals and permissions before promoting any candidate. Existing enabled, blocked and removal controls take precedence.
