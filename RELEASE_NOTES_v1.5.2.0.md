# NatSci-Writing-skills v1.5.2.0

Author research-writing standard adopted from the NatSci_Writing_author revision packs.

## New

- references/research-story-contract.md - governing standard for original research: title as question or supported insight; abstract A1 (stakes, gap), A2 (insight and design), A3 (2-3 decisive result sentences, one third of the text, 1-2 quantitative anchors), A4 (answer and field consequence); exactly three Introduction paragraphs I1-I3; Results headings as complete findings; every substantive paragraph supplying B, Q, D, O and I.
- references/author-release-checks.md - release checklist, including the reader-retell test, case-versus-series labeling and the Markdown audit map.
- assets/templates/research-story-audit.md - title, abstract, introduction, Results and Discussion audit worksheet.
- tools/check_research_story.py - structural check of Markdown manuscripts against a story map (structure only).
- Chinese counterparts: research-story-contract-zh.md, author-release-checks-zh.md and the bilingual audit template.

## Changed

- Author revisions replace our earlier files: results-heading-language, results-architecture, nature-section-craft, manuscript-production, manuscript-outline, editorial-audit. Noun-phrase Results headings, 60-character caps, "Here we show" abstract recipes and six compulsory Results moves are retired for original research; the six evidence roles are optional.
- SKILL section "Author writing standard" added; sections 19/20 rewritten in both languages; section-craft and manuscript-production files in the Chinese skill carry an author-priority notice.
- Counts: 44 English and 44 Chinese references, 24 templates per language.

## Verification

- tools/check_research_story.py --help runs; the audit template carries both languages.
- validate_package.py --strict: PASS; README prose gate: 0 hits.
