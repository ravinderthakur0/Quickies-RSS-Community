# Recovered worldwide audio directory

Recovered from the owner-supplied December 19, 2026 review archive `Quickies_Audio_Review_4b6fa42.zip`. This directory preserves all 120,308 original catalogue rows (68,940 radio, 1,368 briefs, 50,000 podcasts) as separate compressed JSON packs. It contains metadata and source links, not audio recordings.

See [manifest.json](manifest.json) for exact byte sizes, row counts and SHA-256 hashes. Each pack is gzip-compressed UTF-8 JSON with schemaVersion, kind and sources. The original row identifiers and metadata are retained. Potentially private, session-dependent, non-public or otherwise unsuitable URL fields were withheld rather than reconstructed; brief episode media URLs and diagnostic error text were omitted. Some rows consequently have no source URL. An available link is not proof of availability, permission or licensing.

These are review-only files, outside the app's existing active catalogue. All rows have rightsStatus=unverified and appImportAllowed=false. Review applicable permissions, origin, reachability, deduplication, URL safety and removals before promotion or import. Preserve administrator and user exclusions. Do not substitute the full recovery directory for the active catalogue or enable it automatically. No change to Cloudflare, Firebase or app code is required to retain this reference.

The eventual client may download a user-selected eligible pack once, validate its hash, decompress and index on-device, and use publisher streams or feeds directly. The current app does not implement this compressed pack format.
