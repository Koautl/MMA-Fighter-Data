# MMA Fighter Data

A JSON dataset of MMA fighters from UFC Stats and other organizations, including active and retired fighters. The repository is used as a companion data source for [Guess Who MMA](https://guesswhomma.com), but this repository does not establish that the game consumes this file directly.

## Current snapshot

The checked-in snapshot contains **4,407 records**. Every `profileUrl` currently points to `ufcstats.com`, and there are no duplicate `profileUrl` values or exact duplicate records.

The collection is a manually curated public-data snapshot. The repository does not contain a scraper, a reproducible collection script, or a guaranteed refresh schedule. The record-level profile URLs provide provenance for follow-up review, but missing values and historical changes should be expected.

Optional fields currently missing from records:

| Field | Missing records |
| --- | ---: |
| `firstName` | 17 |
| `nickname` | 1,928 |
| `stance` | 801 |
| `dob` | 4,310 |
| `isPriority` | 4,310 |

The validator treats these fields as optional. `lastName`, `height`, `weight`, `reach`, `record`, and `profileUrl` are required for every record in the current schema.

Some source values use `--` to represent an unknown value rather than a missing JSON field. The current snapshot contains this marker in `height` for 268 records, `reach` for 1,884 records, and `dob` for 3 records. The validator reports these markers without silently converting them.

## Schema

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `firstName` | string | No | Fighter first name |
| `lastName` | string | Yes | Fighter last name |
| `nickname` | string | No | Ring nickname |
| `height` | string | Yes | Height as recorded by the source |
| `weight` | string | Yes | Weight as recorded by the source |
| `reach` | string | Yes | Reach as recorded by the source |
| `stance` | string | No | Fighting stance |
| `record` | string | Yes | Wins-losses-draws record |
| `profileUrl` | string | Yes | Source profile URL |
| `dob` | string | No | Date of birth as recorded by the source |
| `isPriority` | boolean | No | Application-specific priority flag |

## Examples

Run the Python example:

```bash
python3 examples/read_fighters.py
```

Run the JavaScript example:

```bash
node examples/read-fighters.js
```

Both examples read the checked-in JSON locally and print the record count and one representative record. They do not access the network or scrape fresh data.

## Validation

The validator checks JSON parsing, top-level structure, required fields, field types, non-empty required values, valid HTTP(S) profile URLs, duplicate profile URLs, and exact duplicate records. Missing optional fields and source `--` markers are reported as warnings rather than treated as invalid records.

```bash
python3 tools/validate_dataset.py
python3 -m unittest discover -s tests -v
```

The test suite uses local valid and invalid fixtures. It does not modify `fighters.json`.

## Sources, usage, and contributions

The dataset documentation identifies UFC Stats as the primary source. Before redistributing or using the data, review the terms and policies that apply to UFC Stats and any other source material. This repository does not currently include a license file, so no license is claimed here.

To propose a correction, open a pull request with the record-level change, the source URL or supporting evidence, and the validator output. There is no guaranteed update schedule. Do not include credentials, private data, or newly scraped bulk data without documenting its source and applicable usage terms.
