# NatSci-Writing-skills v1.2.8.5

AI-tone control release: an English catalogue, a Chinese whitelist system, and paste-ready prompts, with the checkable subset wired into the prose gate.

## New

- **references/ai-tone-control.md** — English AI tone: two lexicon tiers, ten sentence shapes with affirmative rewrites, paragraph and section shapes, academic-specific tells, and negative/positive prompt blocks.
- **references/ai-tone-control-zh.md** — Chinese AI tone as a whitelist: three hard boundaries (information conservation, structure untouched, minimal edit), eleven rewrite rules, five translationese structures, the "not a reason to rewrite" list, and academic adaptation for abstract/results/discussion/methods/captions.
- **assets/templates/ai-tone-prompt-pack.md** (EN/ZH) — negative block, positive block, revision prompt and acceptance list.
- **SKILL section 21 / 二十一** — machine-checkable form versus author judgement, and the bar for adding a rule.

## Changed

- **tools/check_prose_style.py** — Chinese: translationese connectors, "this means" restatements, topic shells, when-clauses, punchline openers, nominalised actions, ordinal headings, zero-subject openings, dense enumeration and long premodifiers; English: meta-openers, "In recent years", aim sentences, "This underscores", empty intensifiers. A 顿号 density metric is reported; the gate fires on per-clause density.

## Attribution

The Chinese rule system and its measurements come from the MIT-licensed **lieflat-less-ai-tone** project (300 AI articles / 1.18 M characters / five models; 329 human articles / 1.65 M characters). Attribution is recorded in NOTICE.md and LICENSES/.

## Verification

- `python tools/validate_package.py --strict`: PASS; manifest current.
- `python tools/check_prose_style.py README.md README.zh-CN.md --fail-on error`: 0 hits.
- Installed copies, plugin library and delivery copy synced to 1.2.8.5.
