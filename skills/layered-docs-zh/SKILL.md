---
name: layered-docs-zh
description: >-
  Use when writing Chinese layered technical handbooks: Layer 0 overview,
  glossary-first, lookup tables, per-topic details, sources.md, conflicts.md.
  Also trigger for 分层文档、导读、词表先行、对照表、工程师手册、白话中文技术文、
  sources/conflicts、往下读、学习用地图. Prefer whenever the deliverable is
  reader-facing docs in Chinese with progressive layers — not a paper, not
  process notes.
---

# Layered Chinese docs

Shape research into a **blog-style guide + engineer handbook** hybrid. Language for final `docs/`: **Chinese**, plain, no AI fluff.

Agent-facing briefs may stay English. Pedagogy brand names (e.g. framework labels from documentation theory) stay out of reader body text.

## Decide up front

Reader · final form · language · checkable Done-when. Keep process in `notes/`; only `docs/` is public.

## Target shape

| Layer | Role | Reader behavior |
|---|---|---|
| **0** | Overview (~3000 汉字 as a default budget, adjust per scope) | Read once |
| **1** | Comparison / lookup tables | Look up, do not read cover to cover |
| **2** | Per-topic detail pages | Open when Layer 0/1 points here |
| **—** | `sources.md` | Abbreviation table + one-link-one-source list |
| **—** | `conflicts.md` | 冲突 / 未核实 / 已否定 — sourced; do not pick a side |

Layer 0 opens with **what the reader must grasp first**, then glossary, landscape / how to choose, then **往下读**.

## Workflow

1. Read [style-rules.md](references/style-rules.md) before drafting prose.
2. Scaffold with [layer-templates.md](references/layer-templates.md).
3. Fill glossary / sources / conflicts from [glossary-sources-conflicts-templates.md](references/glossary-sources-conflicts-templates.md).
4. Weave failure paths and "看起来一样、其实不同" into existing chapters — **no** separate unknowns chapter.
5. Point README at Layer 0 and at conflicts (readers arriving from the repo home need the honesty door).

## Done when

- [ ] Layer 0 can stand alone for a first pass
- [ ] Glossary appears before dense tables
- [ ] Layer 1 is explicitly "查表" not "通读"
- [ ] Every public claim is sourced or listed under 未核实
- [ ] Style rules pass (no slogans, no coined pedagogy labels in body)

## Hand-off

Pairs with `taxonomy-deep-research` (evidence + registry) and `research-preferences` (language, approval, proof-of-reading).
