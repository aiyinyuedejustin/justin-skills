# Source and evidence rules

## Preference order

1. Official product documentation on the vendor's domain
2. Official source code / reference implementation in the vendor's repo
3. Official status pages, OpenAPI/proto, release notes
4. Everything else (blogs, issues, third-party mirrors) — label clearly; never silently equal to (1)/(2)

## Citation mechanics

- **One link = one source.** Link text = vendor + document name (e.g. `PostgreSQL logical replication docs`, `GitHub Actions workflow syntax`).
- Do **not** stack multiple URLs behind one footnote token. That pattern previously produced mass wrong links.
- Record **fetch date** (calendar day in Asia/Shanghai) on the sources page and/or registry.
- Prefer deep links to the exact section; if the site is SPA-only, note the nav path in `notes/`.

## Code as evidence

- Cite repo + path + commit SHA or tag when claiming behavior from code.
- If docs and code disagree → `conflicts.md` row; do not pick a side in reader prose.

## Abbreviation table

Maintain a prefix table in `sources.md` (or equivalent):

| Prefix | Vendor |
|---|---|
| `pg` | PostgreSQL |
| `gha` | GitHub Actions |
| … | … |

Keys are for Markdown link definitions; **visible text stays human** (vendor + doc name).

## What not to do

- Cite a search-result page as the source
- Reuse a key for a different URL across commits without renaming
- Claim "I read the whole repo" without per-file proof (see verification checklist)
