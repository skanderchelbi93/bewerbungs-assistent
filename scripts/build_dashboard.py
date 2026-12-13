#!/usr/bin/env python3
"""Build the standalone dashboard: embeds research/jobs.json, research/meta.json and logos.

Usage: python scripts/build_dashboard.py --private "<private_root>"
Writes <private_root>/dashboard/index.html. Python 3.10+, standard library only.
"""
import argparse, base64, json, mimetypes, pathlib, re, sys

REPO = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = REPO / "dashboard" / "template.html"
SAFE_LOGO = re.compile(r"^logos/[\w.-]+$")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--private", help="private folder (default: read .kit-local.json)")
    args = ap.parse_args()
    root = args.private
    if not root:
        cfg = REPO / ".kit-local.json"
        if not cfg.exists():
            sys.exit("No --private given and no .kit-local.json found.")
        root = json.loads(cfg.read_text(encoding="utf-8"))["private_root"]
    root = pathlib.Path(root).expanduser()
    jobs_file = root / "research" / "jobs.json"
    if not jobs_file.exists():
        sys.exit(f"Missing {jobs_file}")
    jobs = json.loads(jobs_file.read_text(encoding="utf-8"))
    meta_file = root / "research" / "meta.json"
    meta = json.loads(meta_file.read_text(encoding="utf-8")) if meta_file.exists() else {}
    out_dir = root / "dashboard"
    out_dir.mkdir(parents=True, exist_ok=True)

    embedded = 0
    for j in jobs:
        logo = j.get("logo")
        if not (isinstance(logo, str) and SAFE_LOGO.match(logo)):
            j.pop("logo", None)
            continue
        f = out_dir / logo
        if not f.exists():
            j.pop("logo", None)
            continue
        mime = mimetypes.guess_type(f.name)[0] or "image/png"
        j["logo"] = f"data:{mime};base64," + base64.b64encode(f.read_bytes()).decode()
        embedded += 1

    data = json.dumps({"meta": meta, "jobs": jobs}, ensure_ascii=False).replace("<", "\\u003c")
    html = TEMPLATE.read_text(encoding="utf-8")
    marker = '<script id="data" type="application/json">{"meta":{},"jobs":[]}</script>'
    if marker not in html:
        sys.exit("Template data marker not found.")
    html = html.replace(marker, f'<script id="data" type="application/json">{data}</script>')
    out = out_dir / "index.html"
    out.write_text(html, encoding="utf-8")
    print(f"Wrote {out} with {len(jobs)} jobs and {embedded} logos. Open it in a browser.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
