# Wall of Photos and Maps

[![Wall of Photos and Maps: a world map of the photo and map archives in the guide](assets/og.png)](https://servantsofknowledge.github.io/wall-of-photos-and-maps/)

**The world’s photo archives and map collections on one wall and one map: old photo studios, picture archives, photography museums, map rooms and survey offices. Free, works offline.**

A sister of [Wall of Libraries](https://servantsofknowledge.github.io/wall-of-libraries/), [Wall of Archives](https://servantsofknowledge.github.io/wall-of-archives/), [Wall of Museums](https://servantsofknowledge.github.io/wall-of-museums/) and [Wall of Galleries](https://servantsofknowledge.github.io/wall-of-galleries/), all gathered on [The Project Wall](https://servantsofknowledge.github.io/the-project-wall/). A free project of [Servants of Knowledge](https://servantsofknowledge.in/). One static site, no account, no ads, works offline after the first visit.

## Three layers

- **The wall** (`data/photomaps.json`, built by `tools/photomaps.py`): a hand-picked list, each with what makes it special and how to visit or take part.
- **Wikidata** (`data/world-photomaps.json`, built by `tools/world.py photomaps`): every item on Wikidata of this kind with a location, refreshed weekly.
- **OpenStreetMap** (`data/osm-photomaps.json`, built by `tools/osm.py photomaps`): places mapped on OpenStreetMap that Wikidata lacks, scouted weekly.

All data work runs in GitHub Actions (`.github/workflows/`): the weekly world refresh (Wikidata, OpenStreetMap, cities and states, photos, logos), a daily news feed and a weekly photo copy. Nothing needs to be run by hand.

## Add one

Add a row to `A` (or an event to `DAYS`) in `tools/photomaps.py`, run `python3 tools/photomaps.py`, and open a pull request. Places added on Wikidata or OpenStreetMap reach the map at the next weekly refresh.

## Licence

Code: MIT. Data: see [LICENSE-DATA.md](LICENSE-DATA.md).
