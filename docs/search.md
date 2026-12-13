# How to search

## 1. Bundesagentur für Arbeit (main source)

This is the most reliable source. Its pages can be read by automated tools, every advert has a reference number, and you can filter by publication date.

Search URL pattern:

```
https://www.arbeitsagentur.de/jobsuche/suche?angebotsart=1&was=<Suchbegriff>&wo=<Ort>&umkreis=<km>&arbeitszeit=vz&veroeffentlichtseit=7
```

| Parameter | Values |
|---|---|
| `angebotsart` | `1` Arbeit (jobs, also Werkstudent) · `34` Praktikum / Trainee · `4` Ausbildung / Duales Studium |
| `arbeitszeit` | `vz` Vollzeit · `tz` Teilzeit · `ho` Homeoffice · `mj` Minijob · `snw` Schicht/Nacht/Wochenende |
| `veroeffentlichtseit` | days since publication: `1` (24 h), `7` (one week), … |
| `wo`, `umkreis` | city and radius in km; leave both out for all of Germany |
| `was` | search term, URL-encoded (`%20` for a space) |

Detail page: `https://www.arbeitsagentur.de/jobsuche/jobdetail/<Referenznummer>`.

- **Werkstudent:** use `angebotsart=1&arbeitszeit=tz` with `was=Werkstudent <Fach>`.
- **Abschlussarbeit:** use `angebotsart=34` with `was=Masterarbeit <Fach>` or `Bachelorarbeit <Fach>`.

**Check that the filters were applied.** The results page shows filter chips, for example "Veröffentlicht seit: 1 Woche" and "Vollzeit". The listed dates should match.

**Read the detail page of every job you keep.** Record:

- the exact publication text ("Gestern veröffentlicht", "Vor 3 Tagen veröffentlicht");
- the salary, if stated;
- the work mode;
- the hard requirements, especially years of experience and language levels;
- whether it is Arbeitnehmerüberlassung (ANÜ).

Some adverts only link to an external page. Mark those "requirements unverified".

Convert relative dates to an ISO `published` date from today's date. "Vor 30+ Tagen" stays `null`, with `pubText` "vor 30+ Tagen".

**Search broadly.** Run one search per direction the CV supports, typically 3–6 searches with 1–2 terms each. Examples for engineering: automation/SPS, robotics, image processing, test and commissioning, project engineering, plus a broad "<Fach> Berufseinsteiger" or "Absolvent".

## 2. Web search (extra sources)

Run a web search with the job title plus "Berufseinsteiger", "Absolvent", "Junior" or "Werkstudent", and a city if one was given.

| Source | Works for automated reading? |
|---|---|
| **StepStone** detail pages | Usually yes. They show "Erschienen: vor X Tagen". |
| **ingenieur-jobs.com**, **get-in-engineering.de**, **jobvector**, company career pages | Often yes. |
| **Indeed**, **LinkedIn** | No. They block automated reading or need a login. |

For Indeed and LinkedIn, never log in or use the user's cookies. Offer these alternatives instead:

- (a) the user pastes the advert text or link;
- (b) the user sets up job alerts and forwards the emails;
- (c) if the agent has a sanctioned browser tool (for example Claude in Chrome or the Claude desktop app's browser), the user can let it read pages they open themselves.

Apply the same freshness filter to web results. If a date can't be verified, show the job as "date unverified". Don't count it as new.

## 3. What to drop

- Hard requirements the user clearly cannot meet: for example "mindestens 3 Jahre Berufserfahrung" for a graduate, or a Master's degree they don't have.
- Ausbildung or Techniker-only roles, unless the user asked for them.
- The user's exclusions from intake.

Keep borderline jobs as "Clarify first" and name the gap.
