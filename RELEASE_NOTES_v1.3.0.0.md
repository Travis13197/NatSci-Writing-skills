# NatSci-Writing-skills v1.3.0.0

Chinese POS-expression audit, integrated on top of the 1.2.9.2-1.2.9.6 theory-Perspective line.

## New

- **chinese-pos-expression-audit.md / -zh**: seven classes of part-of-speech and expression defects — A word-class misuse, B verb weakening, C particles and modifiers, D preposition frames, E clause structure, F collocation, G register — with three discipline rules (only hit items, conserve information, keep structure), a twelve-step audit procedure and a machine-versus-judgement split.
- **Verb weakening first**: 进行/作出/给予/予以/加以 + noun, abstract nouns as subjects (……的实现), 有着/存在着/具有, 起到/发挥……作用 and stacked 是……的 are repaired by restoring the verb and demoting the noun to object or adjunct.
- **pos-expression-audit-worksheet.md** in both language sets: ten rows, location, rewrite and a per-row completion column.
- **SKILL section 23 / 二十三**: grammar first, then argument, then tone; the judgement boundary for collocation, extended senses and register.

## Changed

- **tools/check_prose_style.py**: pos.weak_verb and pos.prep_through as errors; pos.empty_verb, pos.prep_cause and pos.colloquial as advisories.
- Adopted from the 1.2.9.2-1.2.9.6 delivery line: theory-Perspective guidance, the grp-figure-production-lessons and panel-provenance-and-completeness references, and the documentation updates.
- Counts: 41 English and 41 Chinese references, 21 templates per language.

## Verification

- `python tools/validate_package.py --strict`: PASS; manifest current at 191 files.
- `python tools/check_prose_style.py README.md README.zh-CN.md --fail-on error`: 0 hits.
- Functional test: a synthetic Chinese paragraph with weak-verb frames, 通过……的方式, 存在着, 由于……的原因 and colloquial words fires five new rules and fails the gate; the rewritten paragraph passes.
