# Verification checklist

Run before merge / public push. Independent pass preferred (fresh agent or human).

## Reading proof

If anyone claims "I read everything":

- [ ] Per-file line count (`wc -l` or equivalent)
- [ ] Ending keyword / last heading quoted from the real file end
- [ ] SHA / commit pinned for the tree that was read

Partial reads that were billed as full reads are a hard fail.

## Link sample

- [ ] Sample ~20 links: visible label matches vendor+doc intent; target URL opens the claimed page
- [ ] No stacked citations; each key maps to exactly one URL
- [ ] Fetch dates present on the sources page

## Registry / taxonomy

- [ ] No blank cells that should be `unknown`
- [ ] No guessed enums
- [ ] Late items re-tested against taxonomy; rewrite recorded if needed
- [ ] Conflicts / unverified / rejected each have sources; prose does not "resolve" conflicts

## Process

- [ ] Multi-commit history readable by wave (outline → waves → cleanup)
- [ ] Done-when criteria from the goal file all evidenced
- [ ] Cleanup pass by a fresh agent when reviewers only have small fixes left
- [ ] Freeze once reviewers agree only small fixes remain — no drive-by rewrites

## Anti-early-stop

Do not treat "outline done", "first wave pushed", or "progress report sent" as completion. Stop only when Done-when is evidenced, a concrete blocker is named, or the user said pause.
