# Quickies RSS Community

A public, community-maintained directory of RSS **links**, organized by country and publisher. Browse the directory, suggest a source, report a broken link, discuss improvements or request removal. A GitHub account is needed to submit or comment; browsing is public.

[Suggest a feed](https://github.com/ravinderthakur0/Quickies-RSS-Community/issues/new?template=suggest-feed.yml) · [Report a problem](https://github.com/ravinderthakur0/Quickies-RSS-Community/issues/new?template=report-feed.yml) · [Request removal / complain](https://github.com/ravinderthakur0/Quickies-RSS-Community/issues/new?template=removal-request.yml) · [Community discussions](https://github.com/ravinderthakur0/Quickies-RSS-Community/discussions) · [Contribute](https://github.com/ravinderthakur0/Quickies-RSS-Community/blob/main/CONTRIBUTING.md)

## Browse by country

| Country | Publisher groups | Feed links |
| --- | ---: | ---: |
| [Canada](countries/CA) | 59 | 130 |
| [USA](countries/US) | 322 | 339 |
| [India](countries/IN) | 73 | 281 |
| [United Kingdom](countries/GB) | 115 | 166 |
| [Australia](countries/AU) | 141 | 180 |
| [New Zealand](countries/NZ) | 141 | 153 |

## App integration

Start with [catalogue.json](catalogue.json) ([raw JSON](https://raw.githubusercontent.com/ravinderthakur0/Quickies-RSS-Community/main/catalogue.json)). Each country links to its publisher index, and each publisher has a separate JSON pack. See [SCHEMA.md](SCHEMA.md).

The app suggests national, international and local links using the selected area. Other regions remain optional. Readers can search, select individual links or change the full selection. Checking the terms box and choosing **Download Selected Sources** stages the selected links. Audio choices are global. No subscriptions are added by browsing.

## Source Information & Usage Terms

Quickies is an independent RSS reader and discovery platform that allows users to import publicly accessible third-party RSS feeds and streaming links from a community-maintained directory.

Quickies does not claim ownership of third-party content. Articles, images, trademarks, audio and other materials remain the property of their respective rights holders.

Public availability does not imply unrestricted permission to use, reproduce or redistribute content. Users should review applicable publisher terms before importing or using sources.

Sources are imported at the user's request. Quickies is not affiliated with or endorsed by the listed publishers unless expressly stated.

Sources may be removed or restricted in response to applicable legal requirements or valid rights-holder requests.

## Community and removal

You may choose not to follow any publisher. If any listing is incorrect, unwanted, or raises copyright or other concerns, use the [removal process](REMOVAL.md). Please keep reports factual and avoid posting personal information or secrets. Contributions are reviewed before changes are merged.

## Audio and catalogue maintenance

Choose a type to browse additional links. Counts below include eligible entries from the base catalogue, matching pack and numbered pages. These are directory entries, not claims of licensing or continuous availability.

| Directory | Available links |
| --- | ---: |
| [Radio](audio/radio.json) | 38,312 |
| [News Briefs](audio/brief.json) | 1,298 |
| [Podcasts](audio/podcast.json) | 47,656 |

The [worldwide archive](review/audio-worldwide/README.md) preserves 120,308 historical rows. The expanded directory includes structurally screened HTTPS candidates with untested availability. Private, withheld and restricted entries stay outside the picker. Public listing conveys no licence. See the [audio page index](audio/catalogue.json) for all additional pages.

[Global audio directory](audio/catalogue.json) · [Schema and index refresh instructions](SCHEMA.md). Only public endpoints without known restrictions are offered for user import. The separate review files retain recovered metadata and are never loaded by the app.
