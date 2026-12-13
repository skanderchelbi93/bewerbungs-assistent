# `research/jobs.json` format

`research/jobs.json` holds one array with one object per job. The dashboard reads these fields:

| Field | Type | Example |
|---|---|---|
| `id` | string, stable | `"J07"` |
| `employer` | string | `"Beispiel Automation GmbH"` |
| `domain` | string, optional | `"beispiel.de"`, used by `fetch_logos.py` |
| `logo` | string, set by the scripts | `"logos/beispiel.png"` |
| `role` | string | `"Junior Automatisierungsingenieur (m/w/d)"` |
| `field` | string | `"Automatisierung / SPS"` |
| `city` | string | `"Hamburg"` |
| `mode` | string | `"Hybrid, 2 Tage Homeoffice"` |
| `salary` | string | `"50–65k €"` or `"nicht angegeben"` |
| `salMin`, `salMax` | number, optional | `50000`, `65000` |
| `agency` | boolean | `true` for Arbeitnehmerüberlassung |
| `group` | string | `Recommend`, `Good option`, `Clarify first` or `Not a fit` |
| `score` | number 0–100 | `78` |
| `parts` | object | `{"skills":31,"level":21,"salary":15,"terms":11}` |
| `why` | string | the reason it fits, one line |
| `gaps` | string | what to check, one line |
| `ref` | string | the BA reference number or `"stepstone 12345"` |
| `url` | string, https only | link to the advert |
| `published` | ISO date or `null` | `"2026-12-10"` |
| `pubText` | string | `"gestern"`, `"vor 3 Tagen"`, `"vor 30+ Tagen"` |
| `source` | string | `"Arbeitsagentur"`, `"StepStone"` |
| `checked` | ISO date | when the advert was last opened |
| `folder` | string, optional | the application folder, once prepared |
| `status` | string, optional | `"unavailable"` once the advert is gone (the dashboard hides it) |

`research/meta.json` (optional) can hold these fields:

```json
{
  "title": "Deine Job-Matches",
  "eyebrow": "Werkstudent · Berlin + 20 km · ab 15 €/h",
  "subtitle": "Data, Software, Projektmanagement",
  "lastSearch": "2026-12-13",
  "sources": "Arbeitsagentur + Web"
}
```
