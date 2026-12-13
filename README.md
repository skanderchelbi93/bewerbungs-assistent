# Bewerbungs-Assistent

**An AI job-search kit for Germany: Vollzeit, Werkstudent, Praktikum and more.**
You open the folder in your AI assistant, type **`Start this kit`**, and it takes you step by step:

1. **A few questions:** job type (Vollzeit, Werkstudent, Praktikum …), Bundesland or city, German level, other languages, degree, minimum pay, start date.
2. **Your CV** (PDF, Word or LaTeX) is read and turned into a list of facts you can prove.
3. **Fresh jobs** from the Bundesagentur für Arbeit and the web, filtered to the **last 24 hours or 7 days**.
4. **A dashboard** with company logos, a match score for each job, an **Apply** button, a **Mark applied** check and a **Refresh search** button.
5. **A tailored Lebenslauf and Anschreiben** for each job you pick, as PDF and in its own folder.

Your CV, photo and job list stay in a **private folder on your computer** (`Documents/Bewerbungen-Privat`). They are never uploaded to GitHub.

---

## Quick start

**You need:**

- [Claude Code](https://claude.com/claude-code), or another AI coding agent that reads `AGENTS.md`
- [Python 3.10+](https://www.python.org/downloads/)
- *Optional, for PDF output:* LaTeX: [MiKTeX](https://miktex.org/download) (Windows), MacTeX (macOS) or TeX Live (Linux)

```bash
git clone https://github.com/<your-username>/bewerbungs-assistent.git
cd bewerbungs-assistent
claude            # or open the folder in your AI assistant
```

Then type:

```
Start this kit
```

Later, to look for new jobs:

```
Update my job tracker
```

## What's inside

| Path | What it is |
|---|---|
| `AGENTS.md` / `CLAUDE.md` | The assistant's instructions: the onboarding flow, refresh and hard rules |
| `docs/intake.md` | The questions you will be asked |
| `docs/search.md` | How jobs are found (Arbeitsagentur filters, web sources, freshness) |
| `docs/scoring.md` | How the 0–100 match score works |
| `docs/rules.md` | CV and cover-letter rules (no "Anlagen" line, languages in their own section …) |
| `docs/applications.md` | How each application folder is built and checked |
| `dashboard/template.html` | The glass-style dashboard, used locally or as a Claude artifact |
| `scripts/` | `fetch_logos.py` and `build_dashboard.py` (Python standard library only) |
| `templates/latex/` | Lebenslauf and Anschreiben templates (moderncv) |
| `kit/` | The original [Job Search Workflow Starter Kit](https://github.com/mt-altorshan/job-search-workflow-starter-kit) (MIT): workflow and tracker |

## Good to know

- The assistant **never applies for you, never logs in to job sites and never invents experience.** You review and send every application yourself.
- LinkedIn and Indeed block automated reading. Paste adverts from there, or forward job-alert emails.
- Match scores are the AI's estimates, not the employer's view.

---

### Kurz auf Deutsch

Ordner im KI-Assistenten öffnen und **`Start this kit`** eingeben. Der Assistent fragt nach:

- Stellenart (Vollzeit, Werkstudent, Praktikum …)
- Ort oder Bundesland
- Deutschniveau
- Mindestgehalt

Er liest deinen Lebenslauf und sucht aktuelle Stellen (letzte 24 Stunden oder 7 Tage). Die Ergebnisse zeigt er in einem Dashboard mit Logos, Match-Score und Bewerbungsstatus. Für jede Stelle, die du auswählst, schreibt er einen passenden Lebenslauf und ein Anschreiben. Deine Daten bleiben privat auf deinem Rechner.

License: MIT. See `LICENSE` and `kit/LICENSE`.
