# MMA-Fighter-Data
A collection of MMA fighters that spans fighters from many orginizations and features new and retired fighters

## 🥋 MMA Fighter Dataset

This repository contains a comprehensive JSON dataset of over 4,000 Mixed Martial Arts (MMA) fighters, sourced primarily from UFC Stats. It is ideal for building MMA-related applications, fantasy sports tools, or running statistical analyses on fighter physical attributes and win/loss records.

### 📊 Data Completeness & Quality

* **Ranked UFC Fighters:** Data for all ranked UFC fighters (as of **June 2026**) is 100% fully populated with no missing fields.
* **Niche/Regional Fighters:** Fighters who primarily competed in smaller, regional promotions or had very brief stints in major organizations may have incomplete data or missing fields (e.g., missing reach or stance).
* **Important:** I am a busy person so I will try to update the data as much as I can, but you would like to make a pull request with updated data that is also fine. Thank you for your understanding. If you use this I would appreciate a mention of this repo, that's all!

### 🗂️ Data Schema

The dataset is structured as an array of JSON objects. Below is the breakdown of the available keys for each fighter:

| Key | Type | Description |
| --- | --- | --- |
| `firstName` | `String` | The fighter's first name. |
| `lastName` | `String` | The fighter's last name. |
| `nickname` | `String` | The fighter's official ring nickname. |
| `height` | `String` | Height formatted in feet and inches (e.g., `"5' 6\""`). |
| `weight` | `String` | Weight formatted in pounds (e.g., `"135 lbs."`). |
| `reach` | `String` | Reach measurement formatted in inches (e.g., `"68.0\""`). |
| `stance` | `String` | The fighter's fighting stance (e.g., `"Orthodox"`, `"Southpaw"`, `"Switch"`). |
| `record` | `String` | Professional MMA record formatted as Wins-Losses-Draws (e.g., `"21-5-0"`). |
| `profileUrl` | `String` | URL linking back to the fighter's official UFC Stats profile. |
| `dob` | `String` | Date of birth (e.g., `"Jan 10, 1991"`). |
| `isPriority` | `Boolean` | *Custom App Field:* A boolean used to flag specific fighters for priority UI rendering or fetching in custom applications. |

### 🔍 Example Record

```json
[
  {
    "firstName": "Merab",
    "lastName": "Dvalishvili",
    "nickname": "The Machine",
    "height": "5' 6\"",
    "weight": "135 lbs.",
    "reach": "68.0\"",
    "stance": "Orthodox",
    "record": "21-5-0",
    "profileUrl": "http://ufcstats.com/fighter-details/c03520b5c88ed6b4",
    "dob": "Jan 10, 1991",
    "isPriority": true
  }
]

```
