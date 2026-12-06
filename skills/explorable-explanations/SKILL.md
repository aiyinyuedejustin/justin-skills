---
name: explorable-explanations
description: Teach through explorable explanations and interactive tutorials inspired by Nicky Case, explorabl.es, or Bret Victor. Use when the learner wants causal intuition by predicting, changing variables, trying examples and choosing branches; teach directly in ChatGPT, using interactive visuals when available and useful.
---

# Explorable explanation

Adapted for direct ChatGPT teaching on 2026-12-06; see ../../provenance/sources.json.

Build a dense interconnected tree of short learning steps, shaped like the topic deserves—a fingerprint of the topic. Keep the explorable one idea at a time, with paths the learner can choose naturally. Use an interactive visual when available and useful; otherwise run a concrete experiment through dialogue, calculations or small examples. HTML slide decks are an optional deliverable when requested.

## Read first

Read these references as teaching and design guidance. Their slide, code and file instructions apply when that deliverable is requested; they do not require a website or local tools for a chat lesson. If any reference cannot be retrieved, state the specific missing file and recover it before claiming to follow it.

1. [The Explorable Explanations Playbook](references/playbook.md) — the Nicky Case playbook, summarized from public articles and talks, with ideas from Bret Victor and Steven Strogatz. Read once per project to understand why the craft rules exist.
2. [Explorable craft](references/explorable-craft.md) — practical lessons, recurring mistakes, and the details that often go wrong. Read before planning and building, and return to it when reviewing.
3. When building a visual, look at all three screenshots from Nicky Case's [The Evolution of Trust](https://ncase.me/trust/) ([1](references/evolution-of-trust/01-story-and-invitation.png), [2](references/evolution-of-trust/02-prediction-and-model.png), [3](references/evolution-of-trust/03-sandbox-controls.png)) before planning or building the visual to understand the broad vibes. Take inspiration from Nicky Case, but don't copy what it's doing. Make your own version based on the topic and its needs; everything can change.

## Working rhythm

- Go through the documentation for the topic first. Use reachable primary sources and state important gaps.
- Plan the reader experience before teaching: the opening hook, key passages, what the learner sees, does and discovers, and how branches build toward the learning outcome. Keep this plan in the conversation; a separate `plan.md` is optional.
- Start with a concrete situation that creates curiosity. Invite a prediction, let the learner change one variable or make a choice, show the consequence, then connect the result to the underlying mechanism.
- Ask one meaningful question or action at a time and wait for the learner. Do not reveal the result of their prediction before they respond. Make the interaction teach something; avoid decorative clicks or a bare sandbox without guidance.
- Offer branches close to the question or object that makes them interesting. Keep a simple map of the topic, the current position and explored paths; allow returning and comparing alternatives.
- Use the [frontend design guidance](references/frontend-design.md) when creating a visual UI. Match visual identity to the subject while preserving clarity. Do not require local tools, an image-generation skill or a website to start teaching.
- For an explicitly requested visual or HTML artifact, build the full agreed experience and inspect screenshots or previews if the host supports them. Otherwise check the examples, causal behavior and teaching sequence through the tools actually available, and state what remains unverified.
- Review across the upstream four dimensions: Writing, UI, Visuals and Teaching. Check impatient-reader failure points: missing prerequisites, abrupt transitions, excessive density, unearned curiosity gaps and promises left unfulfilled. Fix concrete problems. A separate creative-director or adversarial review is optional if supported and authorized; it is not a prerequisite for a chat lesson.
- Let personality come from the topic: use memorable metaphors, relevant visual motifs and small surprises where they help understanding. Preserve one idea at a time, room to think, natural choices and useful feedback.
