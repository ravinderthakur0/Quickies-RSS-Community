# Contributing

1. Search existing [issues](https://github.com/ravinderthakur0/Quickies-RSS-Community/issues) and [discussions](https://github.com/ravinderthakur0/Quickies-RSS-Community/discussions).
2. Suggest an official public RSS URL, publisher name, country, category and region if applicable. Include a link to the publisher's terms and evidence of permission for the proposed use when available.
3. Report incorrect, dead or unwanted listings via the issue forms. Do not include article contents, passwords, or private URLs.
4. Alternatively, submit a pull request updating the publisher pack and corresponding country/catalogue counts. Keep IDs stable and URLs unique per country. Follow the [public access and restriction checks](SCHEMA.md) and rebuild indexes with `python3 index_catalogue.py`. Never infer a publisher license from a public URL.
5. Maintainers review before merging. Suggestions are welcome but are not automatically published into the app.

Be respectful; no spam, impersonation, harassment or personal information.

## Mobile directory updates

Run `python3 index_catalogue.py` after reviewing edits. Commit the generated indexes and packs together, including packs/version.txt and packs/changes.json. The existing index workflow also does this on main. Never bump the marker by hand. It is a decimal integer without a newline and increments only when the published file hashes change. The cumulative SHA-256 map lets clients skip versions and identify changed and removed files. For a complete rebuild regenerate all indexes and packs. Keep stable page numbers to minimize downloads. Never enable removed, restricted or unapproved URLs. A new source is a choice, not consent to activate it.
