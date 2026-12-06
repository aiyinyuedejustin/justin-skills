# Dimension design checklist

Decide axes **before** bulk collection. Bad axes waste every later hour.

## Design steps

1. Write the reader's decision: what will they choose / compare / avoid?
2. List candidate axes as questions (not nouns): e.g. "How does a client attach?", "Where does the worker run?"
3. For each axis, define **allowed values** (enum) or "short free text + unknown".
4. **Pilot on ~10 items** that maximize diversity (old/new, big/small vendor, odd shapes).
5. Kill axes that: always take one value; force guesses; duplicate another axis; only matter for one niche item.
6. Freeze the column set; document why each axis survived in `notes/taxonomy-plan.md`.

## Good axis traits

- Orthogonal to sibling axes
- Answerable from official docs or code within one fetch
- Discriminates items the reader actually confuses
- Stable when a 11th item arrives (or you accept a rewrite)

## Bad axis traits

- Marketing adjectives ("modern", "powerful")
- Bundled questions ("easy to integrate and cheap")
- Values that are really a different taxonomy level

## When a new item breaks an axis

1. Stop bulk fill.
2. Propose a rewritten enum or a split into two axes.
3. Re-score **all** prior rows for that axis.
4. Note the rewrite in `notes/` with the triggering item id.

## Optional common axes (add only if the survey needs them)

Access/integration method · adaptation cost to a target harness · prep artifacts · network egress needs · grader determinism vs model judge · single vs multi-container · where the agent runtime lives · orchestration requirements · accelerator needs.

Mark any axis the user did not list but you add as **`[addition]`** in the plan.
