# Cloud-agent working method

For long taxonomy surveys run by cloud agents / coordinators + subagents.

## Roles

| Role | Writes | Does not |
|---|---|---|
| Coordinator | `docs/`, canonical registry, taxonomy plan, merges | Dump raw scrape into public docs |
| Subagents | `notes/` only (fetch logs, draft tables, quotes) | Edit public `docs/` directly |
| Fresh cleanup agent | Link/style/consistency fixes after reviewers agree scope is frozen | Re-open taxonomy without evidence |

## Wave plan

1. **Commit 1:** outline + taxonomy plan + empty registry header + Done-when
2. **Waves:** one topic/cluster per wave; push after each wave
3. **Integration:** coordinator folds notes → docs; updates conflicts/sources
4. **Verify:** independent checklist pass
5. **Freeze:** only small fixes; then stop structural edits

## Final report (coordinator)

Always list:

- Changed files (paths)
- Unverified / conflict items still open
- Only small next steps (or "none — frozen")

## Hard rules

- Do not lower Done-when gates to tick boxes
- Do not install skills into a host skill library unless the user asked
- Do not touch frozen / read-only repos named in the task prompt
- Ask for merge/publish approval when `research-preferences` requires it
