# NatSci-Writing-skills v1.5.0.0

Chinese expression audit rebuilt on the real source: the six-lesson method.

## What changed

- **chinese-pos-expression-audit.md / -zh** replaced: five steps (state the meaning, map the relations, read both senses, route the doubt, re-read the minimal repair), six lessons (01 word classes and layered modifiers; 02 choice, channel, genre, audience; 03 what/how/why, classification, premise and cause; 04 coordination, progression, turn; 05 concrete writing, analogy, metaphor; 06 input, complete qualifiers, retrieval), five checks for argumentative prose, and an output format with confidence levels, a keep-list and a missing-information slot.
- **Worksheet** rewritten: the relation map (predicate, subject, objects, adjectives, adverbs), the doubt table, the six-lesson routing table and the return checklist.
- **SKILL section 23 / 二十三** rewritten around the method; the defect checklist (verb weakening, 的 chains, preposition frames, collocation) stays as a fast pass.
- **Source**: github.com/ditingdapeng/ThinkingLearning/tree/main/chinese-pos-expression-audit. The repository carries no licence file, so this is a rewrite of the method with the source cited; the upstream text and the six lesson files are not copied.

## Verification

- `python tools/validate_package.py --strict`: PASS.
- `python tools/check_prose_style.py README.md README.zh-CN.md --fail-on error`: 0 hits.
- Prose gate and pos.* rules unchanged; the six-lesson method adds the judgement layer above them.
