# The dashboard

`dashboard/template.html` is a single page in a frosted-glass style. It shows each job with:

- the company logo or initials, the job title, the employer and the city;
- a match-score ring and a "New" badge for jobs from the last 24 hours;
- the publication date, the salary and the status (applied or not);
- an **Apply** button (opens the advert) and a **Mark applied** toggle.

It has 24 h / 7 days / All filters and a **Refresh search** button. It runs in one of two modes.

## A. Local mode (works everywhere)

```
python scripts/fetch_logos.py   --private "<private_root>"
python scripts/build_dashboard.py --private "<private_root>"
```

1. `fetch_logos.py` downloads each employer's web icon (from the `domain` field) into `<private_root>/dashboard/logos/`. It also writes `logos-contact-sheet.html` so you can check them. **Look at every logo**: an icon can belong to a different company with a similar name. Put each wrong domain in `<private_root>/dashboard/logos/blocked.txt` (one per line) and run the script again. The page then shows initials for those companies.
2. `build_dashboard.py` writes `<private_root>/dashboard/index.html`. The jobs and the logos are embedded in the file, so the user can just open it in a browser.
3. **Applied ticks** are saved in the browser (localStorage).
4. **Refresh search** copies a message for the agent that already lists the ticked jobs. The user pastes it into the agent.

## B. Claude artifact mode (if the agent has the claude-artifacts tools)

1. Publish `template.html` as an artifact with a `logos/` folder.
2. Declare the capabilities `{"db": {"rules": [{"path": "", "read": "owner", "write": "owner"}]}, "comments": {}}`.
3. Write each job to `jobs/<id>` and the meta to `meta/info` with `db_write`. Put the logos in `logos/` and set each job's `logo` to `"logos/<file>.png"`.
4. The page then reads everything from the database:
   - ticks are stored in `applied/<id>`;
   - **Refresh search** sends a comment to Claude, which wakes an open session, and also stores `requests/refresh`.
5. On every refresh, read `applied/` and `requests/refresh`.

Keep artifacts private (owner-only). They contain the user's job choices.
