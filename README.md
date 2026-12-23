# MMA Fighter Data

[![Dataset validation](https://github.com/Koautl/MMA-Fighter-Data/actions/workflows/ci.yml/badge.svg)](https://github.com/Koautl/MMA-Fighter-Data/actions/workflows/ci.yml)

A JSON dataset of 4,407 active and retired MMA fighters, scraped from [UFC Stats](http://ufcstats.com). It includes a Python validator that runs on every push and pull request.

I built it for [GuessMMA](https://guesswhomma.com), a daily fighter guessing game. The game uses these records with gender and country added.

## Example record

```json
{
  "firstName": "Max",
  "lastName": "Holloway",
  "nickname": "Blessed",
  "height": "5' 11\"",
  "weight": "155 lbs.",
  "reach": "69.0\"",
  "stance": "Orthodox",
  "record": "27-9-0",
  "profileUrl": "http://ufcstats.com/fighter-details/150ff4cc642270b9",
  "dob": "Dec 04, 1991",
  "isPriority": true
}
```

## Use the data

Download [`fighters.json`](fighters.json), or clone the repo and load it directly:

```python
import json

with open("fighters.json", encoding="utf-8") as file:
    fighters = json.load(file)

southpaws = [f for f in fighters if f.get("stance") == "Southpaw"]
print(len(southpaws))
```

There are also runnable [Python](examples/read_fighters.py) and [JavaScript](examples/read-fighters.js) examples.

## Fields

Every value is a string except `isPriority`. UFC Stats uses `--` for unknown values, and the dataset keeps that marker.

| Field | Required | Description | Records without a value |
| --- | --- | --- | ---: |
| `firstName` | No | First name | 17 |
| `lastName` | Yes | Last name | 0 |
| `nickname` | No | Ring name | 1,928 |
| `height` | Yes | Feet and inches | 268 |
| `weight` | Yes | Listed weight in pounds | 0 |
| `reach` | Yes | Inches | 1,884 |
| `stance` | No | Fighting stance | 801 |
| `record` | Yes | Wins-losses-draws | 0 |
| `profileUrl` | Yes | Source page on UFC Stats | 0 |
| `dob` | No | Date of birth | 4,313 |
| `isPriority` | No | Whether GuessMMA can pick the fighter as a daily answer | 4,310 |

Names are not unique, so use `profileUrl` to identify a fighter.

## How it was collected

The [scraper](https://github.com/Koautl/guessmma/blob/main/scripts/scrape.js) lives in the GuessMMA repo and uses Node.js, Axios and Cheerio. It:

1. Reads the UFC Stats fighter list for each letter, pausing between requests.
2. Opens individual profiles for a small set of fighters to get their date of birth. This is why most records don't have one.
3. Removes entries without a last name or weight.

## Validation

```bash
python3 tools/validate_dataset.py
python3 -m unittest discover -s tests -v
```

The [validator](tools/validate_dataset.py) uses only the Python standard library. It fails on missing required fields, wrong types, unknown fields, invalid profile URLs and duplicate records. Missing optional values and `--` markers are reported but allowed.

## Limitations

- This is a snapshot. Records, weights and stances don't update after new fights.
- Height, weight and reach are text, so they need parsing before any calculations.
- Fighters who aren't listed on UFC Stats aren't included.

## Corrections and usage

To suggest a correction, open a pull request with a link to a source.

The data comes from UFC Stats, so check its terms before redistributing it. This repo has no license. It is a fan-made project and is not affiliated with the UFC.
