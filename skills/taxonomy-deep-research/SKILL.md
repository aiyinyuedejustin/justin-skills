---
name: taxonomy-deep-research
description: >-
  Use when surveying many frameworks/tools/APIs across vendors, building a
  taxonomy from evidence, or running deep research that must cite official docs
  and official source code. Also trigger for 分类体系调研、taxonomy、对照表、
  证据驱动分类、多来源深挖、item registry、维度设计、跨厂商/跨框架地图.
  Prefer this whenever the task is "map the landscape then explain layers,"
  not a single-page summary.
---

# Taxonomy + deep research

Generic method for: **decide dimensions → collect evidence → classify → re-test taxonomy when new items appear → hand off to layered docs**.

Do **not** bake topic-specific facts into this skill. Topic scope belongs in the task prompt under `prompts/`.

## Before collecting

1. Lock **reader / final form / language / Done-when** (see `research-preferences`).
2. Separate **`notes/`** (process) from **`docs/`** (reader-facing). Only `docs/` ships public.
3. Write a one-page **outline + taxonomy plan** and commit it before bulk collection.
4. Read references when needed:
   - [dimension-design-checklist.md](references/dimension-design-checklist.md) — before naming axes
   - [item-registry-template.md](references/item-registry-template.md) — before filling rows
   - [source-evidence-rules.md](references/source-evidence-rules.md) — before citing
   - [cloud-agent-working-method.md](references/cloud-agent-working-method.md) — if using cloud/subagents
   - [verification-checklist.md](references/verification-checklist.md) — before merge/ship

## Core loop

1. **Pilot dimensions** on ~10 diverse items (different vendors, ages, shapes). Drop axes that collapse or force guesses.
2. Open an **item registry**: one row per item, fixed columns, source per cell; `unknown` allowed; never invent.
3. Collect in **waves by topic/cluster**. Prefer official docs **and** official source code. Record fetch date.
4. Classify from evidence. When a new item breaks an axis, **rewrite the taxonomy** and re-score prior rows — do not stretch labels.
5. Weave **failure paths** and **looks-same-but-differs** into the chapters that need them (no orphan "unknowns" section).
6. Hand off structure to `layered-docs-zh` for reader docs.

## Done when

- [ ] Registry covers the agreed scope (count + inclusion rule written down)
- [ ] Every non-`unknown` cell has a source; abbreviation table exists
- [ ] Taxonomy re-tested after late-arriving items
- [ ] Conflicts / unverified / rejected claims listed with sources (do not pick a side)
- [ ] Verification checklist run (or blockers named)

## Anti-patterns

- Guessing a cell to keep a table "complete"
- Stacking multiple URLs behind one citation token
- Freezing taxonomy before the long tail arrives
- Topic slogans or pedagogy brand names in evidence notes meant for readers
