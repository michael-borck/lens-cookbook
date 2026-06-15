---
title: "The mock cohorts"
---

Every recipe in this cookbook runs against the small, shared mock cohorts kept
here, so the examples are concrete and reproducible. The submissions are
**deliberately fictional and deliberately varied** — written to make the
analysers' signals *differ*, not to be model answers.

> These are teaching fixtures. The "weak" essay is weak on purpose; the "messy"
> code is messy on purpose. Nothing here is a real student's work.

## `essays/` — three responses to one prompt

Prompt: *"What role, if any, should automated analysis play in assessment?"*
One folder per student (the unit the family treats as a *submission*).

| Submission | Written to be… | So you'll see… |
|---|---|---|
| `ada/`  | distinctive, argument-driven, self-aware | high lexical variety, stands apart in the cohort |
| `ben/`  | competent and conventional | mid-range signals, close to the cohort centre |
| `cleo/` | thin and generic | short, low variety, surface-level |

These drive the document, conversation, and **cohort distinctiveness** recipes,
and the assessment-lens / assessment-bench cohort flow.

## `code/` — two solutions to one task

Task: *summarise a set of student grades (average, top/bottom, pass count)*.

| Submission | Written to be… | So you'll see… |
|---|---|---|
| `submission-1/grades.py` | clean: typed, documented, small functions | low complexity, good style signals |
| `submission-2/grades.py` | messy: one big function, no docs, magic numbers | higher complexity, weaker style signals |

These drive the code-submission recipe.

## Adding modalities

The first pass is **text + code** (deterministic, no media decoding, no model
downloads — see *Reproducibility*). Audio, image, and video cohorts can be
dropped in later as `cohorts/audio/`, `cohorts/images/`, `cohorts/video/`; the
recipes that consume them are noted as "needs media" until then.
