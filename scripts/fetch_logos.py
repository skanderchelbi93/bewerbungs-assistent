#!/usr/bin/env python3
"""Download company web icons for the dashboard.

For each job in research/jobs.json with a "domain" field, fetch the site's icon via
Google's public favicon service, save it to <private>/dashboard/logos/<name>.png and
set the job's "logo" field. Writes logos-contact-sheet.html so the agent or user can
check every logo: an icon can belong to a different company with a similar name.
Add wrong domains to <private>/dashboard/logos/blocked.txt (one per line) and run
again; their files are deleted and those jobs get initials.

Usage: python scripts/fetch_logos.py --private "<private_root>"
Only the company domains are sent to the favicon service; no personal data.
"""
import argparse, html, json, pathlib, re, sys, urllib.error, urllib.request

REPO = pathlib.Path(__file__).resolve().parent.parent
SERVICE = "https://www.google.com/s2/favicons?domain={}&sz=128"


def slug(domain: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", domain.lower()).strip("-")[:60]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--private", help="private folder (default: read .kit-local.json)")
    ap.add_argument("--force", action="store_true", help="download again even if the file exists")
    args = ap.parse_args()
    root = args.private
    if not root:
        cfg = REPO / ".kit-local.json"
        if not cfg.exists():
            sys.exit("No --private given and no .kit-local.json found.")
        root = json.loads(cfg.read_text(encoding="utf-8"))["private_root"]
    root = pathlib.Path(root).expanduser()
    jobs_file = root / "research" / "jobs.json"
    jobs = json.loads(jobs_file.read_text(encoding="utf-8"))
    logos = root / "dashboard" / "logos"
    logos.mkdir(parents=True, exist_ok=True)

    blocked_file = logos / "blocked.txt"
    blocked = {l.strip().lower() for l in blocked_file.read_text(encoding="utf-8").splitlines() if l.strip()} if blocked_file.exists() else set()
    sheet, done = [], {}
    for j in jobs:
        dom = (j.get("domain") or "").strip().lower()
        dom = re.sub(r"^https?://", "", dom).split("/")[0]
        if not dom:
            continue
        name = slug(dom) + ".png"
        target = logos / name
        if dom in blocked:
            target.unlink(missing_ok=True)
            j.pop("logo", None)
            continue
        if dom not in done:
            ok = target.exists() and not args.force
            if not ok:
                try:
                    req = urllib.request.Request(SERVICE.format(dom), headers={"User-Agent": "bewerbungs-assistent"})
                    with urllib.request.urlopen(req, timeout=15) as r:
                        target.write_bytes(r.read())
                    ok = True
                except urllib.error.HTTPError:
                    ok = False  # 404 = no icon known
                except Exception as e:  # network trouble
                    print(f"  ! {dom}: {e}")
                    ok = False
            done[dom] = ok
            print(("  ok   " if ok else "  none ") + dom)
            if ok:
                sheet.append((dom, j.get("employer", ""), name))
        if done[dom]:
            j["logo"] = "logos/" + name
        else:
            j.pop("logo", None)
    jobs_file.write_text(json.dumps(jobs, ensure_ascii=False, indent=1), encoding="utf-8")
    cells = "".join(
        f'<figure><img src="logos/{html.escape(n)}" width="64" height="64"><figcaption>{html.escape(e)}<br><small>{html.escape(d)}</small></figcaption></figure>'
        for d, e, n in sheet)
    (root / "dashboard" / "logos-contact-sheet.html").write_text(
        "<!DOCTYPE html><meta charset=utf-8><title>Logo check</title><style>body{font:14px system-ui;display:flex;flex-wrap:wrap;gap:16px;padding:20px}figure{width:140px;margin:0;text-align:center}img{object-fit:contain;background:#fff;border:1px solid #ddd;border-radius:12px}</style>"
        "<h3 style='width:100%'>Check each logo belongs to the named company; add wrong domains to dashboard/logos/blocked.txt and run fetch_logos.py again.</h3>" + cells,
        encoding="utf-8")
    print(f"{len(sheet)} logos. Check {root / 'dashboard' / 'logos-contact-sheet.html'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
