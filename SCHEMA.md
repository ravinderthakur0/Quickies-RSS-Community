# Catalogue format (version 1)

- `catalogue.json`: countries with ISO alpha-2 code, name, counts and relative publisher-index file.
- `countries/<code>/publishers.json`: publisher IDs, display names, feed counts, relative pack paths.
- Each publisher pack: schemaVersion, country, publisher, id, feeds. Each feed has url, outlet, category, city, region, rightsStatus and appImportAllowed. Null means unspecified.
- Paths are relative to repository root. Clients can fetch the index, then the selected country index, then only selected publisher packs. Use HTTPS, validate responses, cache last good configuration, honor user selection, and do not overwrite user-added feeds.
- Public access and rights are separate. The initial import block was a blanket default. The December 27 check read small response prefixes without credentials. It confirmed 738 news feeds and 572 audio links after merging an empty-query duplicate. The same URL occurs once in each directory. No rights status was upgraded.
- For a public feed or stream, screen the HTTPS URL, check publisher and administrator restrictions and resolve removal requests. Mark unprobed candidates with availability set to untested. Only then set `access` to `public` and `appImportAllowed` to true. Keep `rightsStatus` as `unverified` unless documented rights evidence supports another value. Existing reviewed, permitted records remain supported. An explicit veto, private URL, authentication requirement, removal, or restricted rights status takes precedence. Keep unresolved entries off. No client may change the directory.
- Do not include publisher content, private URLs or credentials. Third-party relay links are not automatically official.

## Quickies selection

Run `python3 index_catalogue.py` after changing a publisher or feed. Commit the regenerated indexes with the packs. A publisher's `choices` array lists [reference, category, region, city] for each eligible link. The reference is the first 16 lowercase hexadecimal characters of SHA-256 of the exact UTF-8 URL. It lets the app match an individual selection after downloading the publisher pack. It conveys no permissions. Each publisher's legacy coverage is an array of [region, city, eligible] triples. An empty region and city mean national coverage. The flag indicates whether at least one feed there permits app import. The app still checks the actual feed permissions on import. An index entry alone never authorizes a feed.

The global [audio catalogue](audio/catalogue.json) uses schemaVersion 1 and a sources array. Each entry has kind (radio, brief or podcast), name, url, rightsStatus and appImportAllowed. Optional country, language, publisher and category describe the source. The public access and restriction rules above also apply to audio.

The review directory is outside all app indexes. Its 478 news candidates include the 467 low-priority workbook rows and 11 additional country or legacy entries. The audio review file retains metadata for unsuitable or parameter-dependent endpoints. Sensitive parameters and private credentials are excluded. Review origin, removals and permissions before promoting any candidate. Existing enabled, blocked and removal controls take precedence.

## Per-source details and global audio packs

The generated publisher index has a `links` object mapping each selectable reference to its public HTTPS URL. Show these links in the info sheet without subscribing the reader. Match the reference and location against the selected publisher pack before import. The `choices` and legacy `coverage` fields remain compatible.

The audio directory combines eligible `audio/catalogue.json` rows with the optional `packs` entry for the requested kind. Only the fixed paths `audio/radio.json`, `audio/brief.json` and `audio/podcast.json` are supported. Each pack has schemaVersion 1, a matching kind, and a sources array. Keep URLs unique across the base and packs. Rebuild and validate with `python3 index_catalogue.py`. The 512 KiB limit applies to each file separately. A removal request should be applied to the published record and must be respected in any future review.

The first expansion used a bounded sample of worldwide archive entries spread across countries and languages. The checks excluded missing, private, credential-bearing and duplicate links, then required a public HTTPS response with a feed, audio or playlist prefix. Rights status remains separate and unchanged. The original archive stays outside the app. Optional `artwork` fields are HTTPS references to externally hosted thumbnails. Do not publish image files, media, tokens or private data. Fetch thumbnails only for selected sources where permitted and retain a fallback icon.

## December 28 directory expansion

The initial migration copied eligible public-facing HTTPS links from historical review records after static checks, including the old blanket review holds and the earlier connectivity-only holds. No live test or rights approval is implied. Historical records remain separate. The indexer never reimports them. Removed sources stay removed. Keep all subsequent explicit restrictions and administrative vetoes.

Edit a publisher file in countries/XX to change its name or feeds. Add a file with a matching id and filename for a new publisher. Delete the pack for removal. Keep the country publisher index for its own metadata and restrictions. For audio, edit the corresponding source in the base, type pack or numbered audio/KIND/NNN.json file. New pages use three digits, schemaVersion 1, kind and sources, at most 3,000 records and 768 KiB. Remove duplicates across files. Use only eligible external URLs without credentials. Never store publisher images or recordings here.

On main the index workflow rebuilds country indexes, country download packs and audio page hashes. Run python3 index_catalogue.py locally before committing when possible. The optional bundle hash references packs/XX.json. The pages map associates each kind and page number with SHA-256 of its UTF-8 file. Clients can reuse unchanged pages and fetch changed ones in parallel. A failed check requires a maintainer to correct the source file. There is no scheduled probing or telemetry collection.

For World coverage, use the publisher's domestic edition in its own country directory. The subjects of international stories can be anywhere. Keep the same feed URL in one edition. Run `python3 index_catalogue.py` after publisher changes to refresh the picker and bulk import data together.
