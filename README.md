# Picons — 220x132 · TRS Gold · All Satellites

Channel logo PNGs for Enigma2/DVB receivers, merged from all ready-made picon sets of one style and republished via GitHub Actions.

## Source

All 220x132 picon sets **picons-trs-gold-220x132-…** by **[GioppyGio](https://gioppygio.it/trs-gold.html)**,
one zip per satellite plus the 34W–70E motor set. The zips are listed in `sources.txt`.

The page has no links for 45E and 68.5E, `sources.txt` adds both zips. There is no 4.0W zip for this style.

The PNGs are not built here. The zips are merged and the PNGs are compressed with `pngquant` before publishing.
If a name is in more than one zip, the file with the newest date wins.

## GitHub Pages

The PNG files and index files are published to GitHub Pages (no git history for binaries):

| Path | Content |
|------|---------|
| `/<logoname>.png` | Channel logo PNG (channel name or service reference) |
| `/info/files.md5` | MD5 checksums of all PNGs |
| `/info/files.map` | Empty, the logos already carry their final names |
| `/info/set.json` | Set description (id, title, size, style, sample picon, file count, update time, source) |
| `/info/srefs.map` | Service reference → logo name, for all PNGs named after a service reference |
| `/info/sources.txt` | Source zips with their ETag of the last published run |
| `/info/source.version` | MD5 of `sources.txt`, used to detect changes |

## Update Schedule

The workflow checks all source zips every **day at 05:00 UTC** and only republishes if one of them has changed.
A manual run or a push to `main` always republishes.

## Repository Contents

| Path | Description |
|------|-------------|
| `sources.txt` | Source zip URLs, one per line |
| `merge-zips.py` | Merges the pngs of all zips, the newest file wins |
| `.github/workflows/` | GitHub Actions workflow |
