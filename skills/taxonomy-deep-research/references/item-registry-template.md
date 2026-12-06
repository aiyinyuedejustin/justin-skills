# Item registry template

Use one table (or CSV) for the whole survey. Scale target is often 70–200 items; columns stay fixed once the pilot ends.

## Fixed columns (minimum)

| Column | Rule |
|---|---|
| `id` | Stable slug; never reuse |
| `name` | Canonical display name |
| `vendor_or_org` | Who ships it |
| `category_draft` | Current taxonomy bucket (may change) |
| `status` | `active` / `deprecated` / `unknown` |
| `primary_doc_url` | One official docs URL |
| `primary_code_url` | Official source/repo URL, or `unknown` |
| `fetched_on` | `YYYY-MM-DD` (Asia/Shanghai calendar date of fetch) |
| `notes` | Short; no reader prose |

Add **dimension columns** only after the pilot (see dimension-design-checklist). Each dimension cell must be either a constrained enum, a short fact, or `unknown`.

## Cell rules

1. **One fact per cell.** If two sources disagree, put `conflict` in the cell and add a row in `conflicts.md` — do not average them.
2. **Source per cell.** Prefer a column like `dimX_source` or a footnote key that maps 1:1 to one URL in `sources.md`.
3. **`unknown` is success.** Leaving a blank or guessing is failure.
4. **No topic overfitting in column names.** Prefer `access_method`, `runtime_shape`, `network_egress` over product-specific jargon unless the whole survey is that product (then put jargon in the prompt, not this skill).

## Example rows (rotated domains — illustrative only)

| id | name | vendor_or_org | category_draft | … |
|---|---|---|---|---|
| pg-logical | Logical replication | PostgreSQL | change-capture | … |
| gha-matrix | Matrix builds | GitHub Actions | ci-fanout | … |
| kafka-cg | Consumer groups | Apache Kafka | competing-consumers | … |
| tb-agent | Terminal agent tasks | Terminal-Bench | agent-env-bench | … |

(Replace with the survey's real items; do not keep these in shipped docs unless in scope.)

## Registry hygiene

- Sort by `id` or by taxonomy bucket — pick one and stick to it.
- When taxonomy rewrites, bump a `taxonomy_version` field on the registry header and re-walk affected rows.
- Subagents may append rows to `notes/`; only the coordinator merges into the canonical registry.
