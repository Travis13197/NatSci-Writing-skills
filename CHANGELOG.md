# Changelog

All notable changes to NatSci-Writing-skills are documented here. The system follows semantic versioning.

## 1.5.2.0 — 2026-12-26

Author research-writing standard for title, abstract, introduction and results, adopted from the NatSci_Writing_author revision packs.

- New references/research-story-contract.md: the governing standard for original research — title as question or supported insight; abstract layers A1-A4; exactly three introduction paragraphs I1-I3; Results headings as complete findings and every substantive paragraph supplying B (background), Q (motivation), D (design), O (observation) and I (interpretation); five review checks.
- New references/author-release-checks.md, assets/templates/research-story-audit.md and tools/check_research_story.py (structural check only; meaning stays with the author).
- Superseded reference files replaced by the author revisions: results-heading-language, results-architecture, nature-section-craft, manuscript-production, manuscript-outline, editorial-audit. Noun-phrase Results headings, 60-character caps and six compulsory Results moves are retired for original research; the six evidence roles are optional choices.
- SKILL gains the "Author writing standard" block and rewritten sections 19/20; the Chinese skill carries research-story-contract-zh, author-release-checks-zh, rewritten results references and notices in the section-craft and manuscript-production files.
- Counts: 44 English and 44 Chinese references, 24 templates per language.

## 1.5.0.0 — 2026-12-12

Chinese expression audit rebuilt on the six-lesson method of the source skill.

- references/chinese-pos-expression-audit.md and -zh rewritten: five-step procedure (state the meaning, map relations, read both senses, route the doubt, re-read the minimal repair), six lessons (word-class combination and layered modifiers; choice, channel, genre, audience; what/how/why writing, classification, premise and cause; coordination, progression, turn; rhetoric, analogy and metaphor; input, qualifiers, retrieval), five checks for argumentative prose, and the output format with confidence levels and a keep-list.
- The seven-class defect checklist stays as a quick pass inside the same reference; the prose gate and its pos.* rules are unchanged.
- Worksheet rewritten to the five-step map plus the routing table.
- SKILL section 23 / 二十三 rewritten; the source repository (ditingdapeng/ThinkingLearning) is cited and the text is a rewrite, not a copy, because the source carries no licence.

## 1.4.0.0 — 2026-12-12

Peer review, response and polish release.

- New references/peer-review-and-response.md and -zh: twelve concern axes with observed frequencies from 1,287 Nature PRFs (experimental-design 6776, figures 6379, claim-moderation 3824, novelty 3185, reproducibility 2751, writing 2513), a per-manuscript severity model, six reviewer-set fingerprints over nine method families, the four-part report, twenty-one response strategies in three groups, eight statuses and the revision loop.
- New templates review-report.md (editor letter, reviewers with roles and confidence, synthesis, task table) and revision-task-table.md (strategies, statuses, location discipline), in both language sets.
- New tool tools/review_scaffold.py: --manuscript detects method families and prints the reviewer set with a per-role scaffold; --comments assigns axes and builds the task table.
- SKILL section 24 / 二十四: evidence anchoring, smallest-move rule, DRAFTED as the failure state, self-review before submission, and the polish order (argument, grammar, tone, format).
- Provenance: taxonomy and frequencies distilled from the published description of nature-review-studio; no text or code copied.

## 1.3.0.0 — 2026-12-12

Chinese POS-expression audit release, on top of the adopted 1.2.9.2-1.2.9.6 theory-Perspective line.

- New references/chinese-pos-expression-audit.md and -zh: seven classes of part-of-speech and expression defects (A misused word class, B verb weakening, C particles and modifiers, D preposition frames, E clause structure, F collocation, G register), three discipline rules (only hit items; conserve information; keep structure), a twelve-step audit procedure and a machine-versus-judgement split.
- Verb weakening leads the priority: 进行/作出/给予/予以/加以 + noun, abstract nouns as subjects (……的实现), 有着/存在着/具有, 起到/发挥……作用, stacked 是……的 — restore the verb and demote the noun.
- New template assets/templates/pos-expression-audit-worksheet.md in both language sets: a ten-row worksheet with location, rewrite and a per-row completion column.
- tools/check_prose_style.py adds the locatable subset: pos.weak_verb and pos.prep_through as errors; pos.empty_verb, pos.prep_cause and pos.colloquial as advisories.
- SKILL section 23 / 二十三 states the order of work (grammar, then argument, then tone) and the judgement boundary.
- Adopted content from the 1.2.9.2-1.2.9.6 delivery copy: theory-Perspective guidance (sections 4.0, 4.4, 13.3B), the two new figure references (grp-figure-production-lessons, panel-provenance-and-completeness) and the accompanying documentation.

## 1.2.9.6 — 2026-12-05

- Added bilingual Perspective guidance in §13.3B that traces target cell tasks through parts, assembly and chassis to measured function. An inert two-time reporter shows how identical marginals admit different same-unit success fractions, with a lower bound of 25 percentage points on worst-case absolute error under the stated information constraint. Independent prediction tests assess model performance.
- Distinguished molecular identity, model coordinates, biological state, observed readout and task score. Defined virtual parts as versioned queries anchored to independent measurements, with typed state interfaces and separate evidence for each direction of circuit–host attribution.
- Specified forward explanation, constrained target-backward design, evidence endpoints by level, and equal-assay-budget comparisons against measured-part baselines with family, topology and chassis holdouts. Routed both main skill guides from §§4.0 and 4.4, synchronized version metadata and rebuilt the manifest.

## 1.2.9.5 — 2026-12-02

The English and Chinese main guides now contain a sentence-level theory-abstract check (§4.0): preserve the author’s order and scope, explain why the theory is needed before introducing existing models, define the new framework through biological quantities, and distinguish attainable performance bounds from confidence intervals.

## 1.2.9.4 — 2026-12-02

Refined the bilingual discipline-level theory Perspective workflow after a full structural rewrite.

- Substantive abstract feedback now propagates through every affected manuscript location within the author's authorized revision scope; abstract-only edits leave other passages untouched and logged.
- The synthetic-biology storyline makes cellular task → parts → assembled circuit → chassis context → measured output explicit. It distinguishes comparable measurements, predictions for assembled combinations and portability, while crediting existing quantitative evidence across conditions and combinations.
- Added falsifiable criteria for representation geometry, including the metric, independent quantity, baseline, comparison and failure outcome. Predictive success is not evidence by itself for a physical manifold.
- Separated design, shaping and connection claims and their evidence; theorem/corollary, empirical hypothesis, published measurement and decision validation; error bounds, equivalence and target attainment. Standardization is limited to validated domains.
- Added high-level symbolic and ordinary fluorescence-reporter examples, explicitly scoped as non-dual-use conceptual illustrations. Synchronized companion skills, playbooks, entry points, package metadata and manifest.

## 1.2.9.3 — 2026-12-01

Discipline-level theory Perspective guidance for synthetic biology, aligned across the English and Chinese skills.

- Added operational writing and review guidance for naming/scope, the synthetic-biology design objective, gene-switch states → inter-part assembly/circuits → Device/System, and the separate inferential roles of Boolean logic and ODEs.
- Connected mathematical relations to molecular mechanisms and design decisions; added a counterexample and a worked SynBioMath example, including a concentration balance, a conditional prediction and a whole-manuscript review of substantive abstract comments.
- Updated paper-writing playbooks, defensive-writing checks and Perspective outline templates. Empirical headline claims retain number/comparison/condition requirements; pure theory claims use definitions, assumptions, scope, derivation and falsifiable consequences without a required empirical headline number. Scientifically warranted causal predicates and necessary conditions remain available.
- Synchronized README, citation/version metadata, skill changelogs, coverage/architecture/usage documentation and manifest for standalone compatibility.

## 1.2.9.2 — 2026-11-30

- The Chinese skill adds a semantic review for interdisciplinary manuscripts. Reviewers retell the abstract, identify terminology and referents, check symbols, units and assumptions against the system described, and trace predictions to evidence and falsifying observations.
- The playbook distinguishes authorized structural rewriting from whitelist-only polish. A conceptual gene-switch example illustrates circuit topology before integrals and geometry as a testable hypothesis.
- Package and companion versions are synchronized at 1.2.9.2.

## 1.2.9.1 — 2026-11-30

README rewrite: the front door now describes what the skill can actually do at 1.2.9.0.

- Both READMEs are restructured around five capabilities - draft, assemble and format, audit, revise and submit - and the six submission gates, instead of the 1.2.5-era feature list.
- Counts corrected: 38 English and 40 Chinese references, 20 templates per language, plus the journal-template folder and the journal tooling.
- New sections on registers (life science, AI/CS, mathematics, physics), the six-stage playbook, the measured style gate and the whitelist discipline.
- Third-party attribution now names all three upstream projects (nature-skills Apache-2.0; anti-defensive-writing MIT; lieflat-less-ai-tone MIT).
- Quick start gains journal assembly, register-specific drafting and the AI-tone gate as entry points; Verify lists the journal checker.

## 1.2.9.0 — 2026-11-30

Discipline registers and the paper-writing playbook: the skill can now write a complete paper in a specific field, not only clean up sentences.

- New references/discipline-registers.md and -zh: the register contract per field (evidence unit, verb ceiling, definition duty, assumed reader) for AI/computer science, life sciences, mathematics and physics, with field-specific AI-tone failure modes and before/after pairs, cross-field rules, and Chinese-journal conventions.
- New references/paper-writing-playbook.md and -zh: six stages with one gate each - claim, evidence map, outline and claim ladder, paragraph contracts per section, sentence pass, assembly and format, twenty-item adversarial read - plus a failure taxonomy (section-shaped text, claim laundering, evidence inflation, citation decoration, hedge fog, template symmetry, process narration, recap prose) and a director prompt.
- ai-tone-control.md gains the community-documented tells that survive scrutiny (false ranges, correlative overuse, equivocation seesaw, treadmill, uniform paragraph length, five-paragraph essay, puffery, placeholder nouns, absence of specifics) and, equally important, a "not tells here" list: curly quotes, Oxford commas, title case, emoji, perfect grammar, sentence-length variance, passive voice, nominalisation, terminological repetition and single punctuation marks must not be "fixed".
- SKILL section 22 / 二十二 states the register-first rule and the playbook order.

## 1.2.8.6 — 2026-11-30

Evidence pass on the English side, folded into the AI-tone release.

- references/ai-tone-control.md now carries the one large biomedical measurement we have: Kobak et al., 15.1 million PubMed abstracts (2010-2024), at least 13.5% of 2024 abstracts LLM-assisted (up to 40% in some sub-corpora); excess frequency for delves (r = 28.0), underscores (13.8), showcasing (10.7); excess prevalence gaps for potential (0.052), findings (0.041), crucial (0.037); the ten most discriminative words (across, additionally, comprehensive, crucial, enhancing, exhibited, insights, notably, particularly, within; Delta = 0.134).
- The reference now states the drift explicitly: the overused lexicon changes with model generation, so absence of a word is not evidence of human writing and a synonym of an overused word is not automatically safe.
- Five sentence shapes added: dangling -ing clauses, synonym cycling, unsourced attribution ("experts argue"), era filler, sentence-initial additive chains.
- Prompt lists rebuilt to twelve negative and twelve positive items, merging this skill's rules with the research pass (trailing -ing, additive chains, synonym cycling, unsourced attribution, asymmetry, one awkward-but-precise sentence).
- tools/check_prose_style.py adds sentence-initial Additionally/Moreover/Furthermore chains, unsourced attribution, era filler (gate) and dangling -ing clauses (advisory).

## 1.2.8.5 — 2026-11-30

AI-tone control release: an English catalogue, a Chinese whitelist system, and paste-ready prompts.

- New references/ai-tone-control.md: two-tier English lexicon, ten sentence shapes with affirmative rewrites, paragraph and section shapes, academic-specific tells (Methods boilerplate, aim sentences, novelty inflation, hedged results), and positive/negative prompt blocks.
- New references/ai-tone-control-zh.md: the whitelist method — three hard boundaries (information conservation, structure untouched, minimal edit), eleven rewrite rules (翻案腔, dense enumeration, adjacent-sentence isomorphism, dash abuse, colon abuse, ordinal headings, idealised personification, abstraction covering existing data, punchline openers, five translationese structures, zero-subject paragraph openings), the "not a reason to rewrite" list, academic-adapted guidance and prompts.
- The Chinese rules and their corpus measurements come from the MIT-licensed **lieflat-less-ai-tone** project (300 AI articles, 1.18 M characters, five models; 329 human articles, 1.65 M characters); attribution is recorded in NOTICE.md and in the reference.
- New templates ai-tone-prompt-pack.md (EN/ZH): negative block, positive block, revision prompt, acceptance list.
- tools/check_prose_style.py gains the locatable subset: translationese connectors, "this means" restatements, topic shells, when-clauses, punchline openers, nominalised actions, ordinal headings, zero-subject openings, dense enumeration, long premodifiers; English meta-openers, "In recent years", aim sentences, "This underscores", empty intensifiers. A document-level 顿号 density metric is reported; the gate fires on per-clause density, not document density.
- SKILL section 21 / 二十一 states the split between machine-checkable form and author judgement, and the rule that a new rule needs a locatable trigger, an information-preserving rewrite and evidence it is not human common usage.

## 1.2.8.3 — 2026-11-27

Documentation synchronization release.

- docs/ARCHITECTURE and docs/ARCHITECTURE.zh-CN now list the defensive-writing, results-architecture, results-heading and journal-template layers, and the five journal tools (journal_spec, make_journal_template, build_manuscript, check_journal_format, fetch_journal_templates).
- docs/COVERAGE-AUDIT and its Chinese edition carry the 1.2.7.0-1.2.8.2 layers (structural AI metrics, defensive writing, journal templates, results headings, results architecture) and the current version stamp.
- skills/natsci-writing-zh/VERSION was still 1.2.8.0; all version files and frontmatter are now 1.2.8.3.

## 1.2.8.2 — 2026-11-27

Results-as-discovery release, derived from a manuscript revision where the Results read as a pipeline and the headings had been truncated to satisfy a character limit.

- New references results-architecture.md and results-architecture-zh.md: six-move Results narrative (existence, mechanism, diversity, coverage, origin, boundary), a five-function paragraph contract (question, design, observation, interpretation, boundary), and a rule that Results must not open with software or an analysis inventory.
- SKILL section 20 and 二十 state the operative rule.
- Section 19 heading limit relaxed from 40 to 60 characters and from eight to twelve words: completeness now takes priority over brevity; a short label is not a scientific Results heading.
- Why: the previous release could produce technically valid but incomplete headings and a Results section that described what was run instead of what was found. Both are now explicit gates.

## 1.2.8.1 — 2026-11-27

Results-subheading language release, derived from a manuscript review where technically valid Results headings read as slogan fragments.

- New references results-heading-language.md and results-heading-language-zh.md: object/process/finding rule, 40-character and eight-word limits, parallelism, no metaphor, no undefined local shorthand, no verb-only slogan, no first-person opener, evidence-matching and an audit procedure.
- SKILL section 19 and 十九 state the operative rule and bad/good pairs.
- Why: the prose gate checks sentences, not headings; a heading can pass every prose metric and still be unclear to a reader. Heading language is now a named audit item, separate from prose.

## 1.2.8.0 — 2026-11-26

Journal-template and manuscript-assembly release: papers are filled into a journal template and mechanically verified, with **Nature as the default format** and Science as the second target.

- **Specs** (`assets/journal-templates/specs/`): page geometry, typography, fixed section order, abstract range, reference cap and style, figure widths and dpi for Nature Article and Science Research Article. Every block carries a confidence tag (official / secondary / default).
- **Templates**: `tools/make_journal_template.py` generates a .docx (A4/Letter, 1-inch margins, 12 pt Times New Roman, double spacing, continuous line numbers, page numbers, one style per element) and a LaTeX skeleton, so assembly works without the publisher's file. `tools/fetch_journal_templates.py` lists the official publisher pages, imports a browser download, records its sha256 and verifies it; the builder then borrows the official styles.
- **Assembly** (`tools/build_manuscript.py`): markdown or JSON in, formatted .docx out. Introduction/Results/Discussion fold into the main text as level-3 subheadings, [1]-style citations become superscripts, authors and affiliations come from front matter, missing required sections are reported and never invented. A JSON build report records sections, word counts and reference counts.
- **Checking** (`tools/check_journal_format.py`): page size, margins, continuous line numbering, body and abstract font/size/line spacing, required sections, section order and superscript citations are critical; abstract length and reference count are warnings.
- **Submission gate order** (SKILL section 18 / 十八): assembly → format → prose gate → claims and statistics → figures → package. All six pass before submission.
- Examples: `examples/journal-demo/` contains working Nature and Science manuscripts plus their build reports.
- The official publisher templates are not redistributed: `tools/journal_template_sources.json` records where they live and the importer verifies them after a manual download.

## 1.2.7.0 — 2026-11-25

Defensive-writing control and anti-AI-prose release, integrating the open-source **anti-defensive-writing** skill.

- New reference defensive-writing-and-argument-selection.md (English) and -zh (Chinese): the press-release principle, argument selection before wording, the three-question test, battlefield choice ("name the game you win"), space-follows-argument, one-duty-per-experiment, a ban on chronology, permission to restructure the story, a per-section defensive audit, a seven-pass revision protocol and a measured gate table.
- Added the boundary that keeps anti-defensive rules from becoming overclaiming: rhetorical hedging versus epistemic calibration, a deletion test, a hedge-diagnosis table and six absolute prohibitions (no claim without evidence; no deletion of a reading-changing limitation; no null rewritten as a positive; no generalisation past the system; no hidden comparator; integrity rules override style).
- writing-diagnostics section 4A in both languages: structural AI tells — uniform sentence length, the template paragraph (topic, three supports, recap), glue sentences — with a before/after pair and the metric table.
- tools/check_prose_style.py: new rule families (defensive.one_might_argue, defensive.still_lags, defensive.plays_role, ai.roadmap, contrast.comma_not; Chinese ai.zh_suizhe, ai.zh_yiyi, ai.zh_yaocai, defensive.zh_qianxu, defensive.zh_tiaojian, ai.zh_chubu), an advisory tier for marks that are sometimes legitimate, and two new modes: --metrics (sentence-length CV, hedge, recap, limitation, triad, nominalisation and em-dash densities) and --gate (fails on an ERROR hit, a defensive or AI marker, or an out-of-band metric).
- SKILL section 17 (English) and 十七 (Chinese) state the operative rules; the final-check list gains a defensive-argument gate; section 3 links to the new reference.
- Fixed while releasing: skills/natsci-writing-zh/VERSION still read 1.2.6.6, and CITATION.cff still carried placeholder repository URLs.

## 1.2.6.8 — 2026-11-25

- Reflow addendum: a log-scaled axis can inflate the measured row pitch and leave a large internal blank band even when every artist is inside the axes. If a plate develops an unexplained blank band, test the log axis; for a narrow dynamic range use a linear axis, or reserve enough explicit vertical space and recheck the content-extent audit.

- Visible-body addendum: audit PolyCollection/LineCollection paths, not only scatter offsets; extend violin KDE grids by about 1.5 bandwidths (flat caps fail); extend density-contour grids by about 6%; give points on 0/1/thresholds a 2-4% marker margin; check rendered rasters at final display width; serve versioned raster URLs or no-store headers.

Universal data-extent release, derived from a full panel audit of the PGv3
six-figure plate set where several axes still truncated real observations,
confidence intervals or long-tailed controls.

- Every quantitative panel must display the full data extent on both axes;
  limits are computed from the current data, not copied from earlier versions.
- Threshold views require a full-range companion; hidden zero-valued endpoints
  fail.
- The audit compares data extrema with sorted limits in value space, handles
  inverted and log axes, and records clipped-point counts and overshoot per
  panel.
- Default collection offsets and legend proxies are excluded from the count.
- After extending limits, explicit ticks replace auto-locators outside view.

## 1.2.6.7 — 2026-11-25

Evidence-density and visual-finish release, derived from the PGv3 six-figure
review where technically valid plates still read as sparse and rough.

- Every analytical panel must carry at least three evidence layers
  (observations, distribution, estimate with interval, reference line, effect
  size, cross-condition contrast, structural annotation); the layer count is
  audited.
- Means-only bars and single series without band, points or rug fail; a
  two-category bar panel requires a companion distribution in the same figure.
- Repeated dimension-swap charts (algorithm, rule, environment with the same
  encoding) fail unless one variant adds a distribution, contrast or mechanism
  layer.
- Visual finish: semantic fills with an alpha hierarchy, registered colours for
  every whisker and edge, no default #000000, no mostly empty panels.
- Figure-level rhythm: each row carries a distinct evidence role.
- Implementation recipes added for layered distributions, regression bands and
  dose-response ribbons.

## 1.2.6.6 — 2026-11-24

Projection-extent, structural-cartoon and HTML-claim release, derived from a
full redraw of the PGv3 exploratory growth plates.

- Projection panels must cover the complete data extent: zero clipped points,
  limits recomputed from the current data, explicit ticks instead of a stale
  automatic locator.
- PCA/t-SNE/UMAP panels require equal x/y unit length with equal spans and a
  square axes box.
- Fold-evidence panels must use cartoon/ribbon geometry; surface-only renders
  are no longer acceptable as fold evidence.
- Non-focal loops and background chains use grey at 20% transparency (about
  80% visible); focal folds stay opaque.
- Structure tiles reserve an auditable label band at 10 pt equivalent; labels
  never cover molecule ink.
- Added a pre-render structure-file gate: element columns 77-78 right
  justified, guide atoms equal to C-alpha count, non-empty FASTA. Predicted
  PDB writers that left-justify elements turn CA into calcium and produce
  blank cartoons; the rule records source and corrected SHA-256.
- HTML reports must bold Results topic sentences, decisive numbers, logical
  turns, abstract conclusions and caption inference clauses (1-3 spans per
  paragraph).
- HTML figure elements must display a 600 dpi raster and link SVG/PDF
  separately; rendered-page screenshots at the figure position replace the
  naturalWidth check alone.

## 1.2.6.4 — 2026-11-24

Star-notation and horizontal-legend release, derived from a second
panel-by-panel audit of the CellAuto figures.

- Replaced in-plot q text with conventional `****/***/**/*/n.s.` markers.
- Kept exact q values, adjustment methods and comparison keys in captions
  and source tables.
- Added CI bands and representative significance markers to continuous
  effect curves so adjacent star labels cannot collide.
- Changed legend priority to horizontal header first, direct labels second
  and right-side columns last.
- Added compact state-transition labels (`C→C`, `T→C`, `T→T`, `B→B`).
- Made panel title and letter anchors rise above the rendered header legend.
- Added full-panel regressions for Fig. 12 g/h, Fig. 14e and Fig. 15b.
- BioNoether structure regression: context cartoons use ChimeraX
  `transparency 20` (about 80% visible) with a white depth cue beginning at
  0.75; opaque key cartoons and side-chain sticks remain the foreground.
- A structure panel contains one molecular object. Complete and local views are
  separate panels, and local views retain six residues on each side of the hit.
- BioNoether complete-cell gutters use the author-confirmed `0.27–0.29 w`
  range, default `0.28 w`, replacing the earlier `0.40 w` spacing.
- Structure raster labels use 52 px source type, audited at 5–7 pt in the final
  HTML; the ordinary 10 pt screen rule is not applied mechanically to raster
  residue labels.
- Biological terminology and reader-facing language rules now cover GB1,
  1PGA, Olson data, q/Q scores, forbidden AI-style labels and per-panel
  semantics.

## 1.2.6.3 — 2026-11-24

Legend, tick, headroom and significance regression release, derived from a
panel-by-panel audit of the CellAuto report.

- Added a hard legend–data separation gate. Short series use one-word labels;
  direct labels are limited to four series and preserve spacing as an
  axes-fraction stack; denser series move to a horizontal header legend or a
  reserved right-side column.
- Added `legend_data_occlusions` and `zero_legend_data_occlusion` to the release
  contract. A plate fails when any legend, direct label or series text covers a
  point, line, interval, bar, matrix or structure.
- Protected x/y axis titles during tick-collision handling. Numeric axes retain
  four to six major ticks. Categorical labels are abbreviated, rotated only
  when genuinely long, and reduced to two to four evenly spaced ticks selected
  from rendered bounding boxes rather than every-other-plus-last sampling.
- Added `axis_tick_completeness` and `all_axes_have_visible_ticks`; every axis
  keeps at least two interpretable ticks, and `sparsified_tick_labels` cannot
  contain an axis title.
- Made panel header height depend on the top y-tick bbox, text height and a
  minimum clearance above the axes. Fixed header ratios remain only a lower
  bound and are remeasured after final panel scaling.
- Added linear and log range headroom. Non-negative proportions keep zero and
  add upper space; near-saturated variables may use baseline-relative change,
  recovery gain or completion gain with the denominator retained.
- Added real-comparison significance rules. Bar, box and violin brackets use
  the same grouping, independent unit, denominator and direction; forest plots
  place adjusted q values outside the plotting area; panels without a formal
  comparison remain descriptive.
- Added distribution transparency guidance: observations about 0.50 alpha,
  violin fill about 0.28 and box fill about 0.38.
- Updated bilingual figure design, production, craft, journal-standard, panel
  layout, R50, HTML/data verification, academic-prompt and SKILL gates.

## 1.2.6.2 — 2026-11-24

Final-footprint and evidence-density regression release, derived from a full
audit of the CellAuto report's main, supplementary and generation figures.

- Added the HTML effective-font rule: native Matplotlib point sizes are not accepted unless the final PNG width, browser CSS width and downsampling ratio are recorded together. A nominally 10 pt label in a 6,500–9,700 px raster displayed at about 1,384 CSS px failed because its effective size fell to roughly 2–7 pt.
- Added fixed physical canvas families for regular grids. A 3×3 plate now starts from a 72 mm data-box target, 28.8 mm complete-cell gutters and a fixed outer label band; a single long legend, y tick or comparison name cannot expand one column into a central blank corridor.
- Prohibited absolute `set_label_coords(-0.55/1.55)` positioning for long y labels. Comparison names are abbreviated in the tick rail, exact estimands remain in axis titles, captions and source tables, and axes use fixed label padding.
- Added a release gate that reports `effective_font_size_audit.tsv`, `column_cell_width_audit.tsv` and `panel_role_audit.tsv` for every quantitative figure; the last table records points, intervals, bars, matrices, thresholds and direct annotations per panel.
- Added the duplicate-estimand rejection: Main Fig. 7 g/h previously repeated the completion and recovery-defined summaries in e. They now show damage-matched before/after recovery tracks and damage-denominator anatomy.
- Added numeric-length layouts for distance-response figures, avoiding 12–24 long categorical bars whose labels widened columns and removed readable axes area.
- Added the ordered-dimension rule: length, time, dose and information levels stay on continuous axes; action arms and conditions use colour/shape/hatch instead of one categorical tick per length-by-condition combination.
- Added rendered-page lazy-image verification: supplement cards must reserve an aspect ratio/minimum height, every collapsed `<details>` is opened, and all images must reach `complete && naturalWidth > 0`.
- Calibrated internal blank-band acceptance: multi-panel figures with 0.38–0.42 w complete-cell gutters use a 0.18 full-image limit; isolated structure rasters keep 0.14.
- Updated the prompt library, figure production, information-density, journal standards, panel layout and R50 regression references with these checks.

## 1.2.5 — 2026-11-24

AI writing and AI figure integrity release, based on a broad policy review of Nature Portfolio, Science/AAAS, Cell Press, Elsevier, Springer Nature, PLOS, ICMJE, COPE and current surveys.

- Added references/ai-figures-and-visual-integrity.md (plus Chinese edition): data vs conceptual figures, publisher AI-image policies, absolute prohibitions, disclosure framework, provenance record, prompt/data hygiene, copyright/licensing, reviewer boundaries and a negative checklist.
- Expanded ai-use-and-writing-integrity.md (EN/ZH): 2026 policy clarifications, AI-writing negative list, image-policy pointer, reviewer/editor boundaries, detection/translation/licensing, and additional audit gates.
- Added templates: ai-image-provenance-record.md and ai-negative-checklist.md (19 templates per language).
- Extended figure-production, figure-craft and figure-standards references with AI-image gates; added SKILL 9.0 AI figure gate, AI negative gate in revision, and final gates for AI writing and figures.
- Updated README, docs, architecture, usage, coverage audit, versions, manifest and release package.
- Sources include Nature Methods 2026, Nature Materials 2026, Nature Geoscience, Science cover-image policy, Elsevier June 2026, Cell Press, Springer Nature, PLOS, ICMJE 2026, COPE, and arXiv 2603.16159.

## 1.2.2 — 2026-11-23

Perspective and theory-manuscript release, derived from the complete mirror-world hypothesis project, its design documents, final bilingual manuscript, audits, figure prompts and author conversation.

- Added references/nature-perspective-production.md and references/mirror-world-case-study.md (plus Chinese editions): Nature Perspective format, six-section architecture, full-paragraph rule, five-level evidence hierarchy, conceptual figure production, bilingual workflow, editing modes, three-discipline review, and a worked mirror-world case.
- Added templates: Perspective outline, editing scope/change log, conceptual-figure brief (17 templates per language).
- Added SKILL sections 3.3 (editing modes and author-text fidelity), 4.4 (Perspective production and theory manuscripts), 9.7 (conceptual figures), plus final gates for full paragraphs, 2–3 bold key sentences per subsection, one boundaries paragraph, references before periods, placeholder integrity and bilingual parity.
- Expanded the prose-style checker with exact Chinese/English constructions for "not X but Y", "not ... rather than", "并不……而是", "不……，而是".
- Captured project lessons: author Chinese is authoritative; light polish preserves claim order; tracked changes/yellow highlights on a copy; no caveat creep or noun stacking; mathematics must carry biological meaning; figures are one integrated argument; AI disclosure states the real scope.
- Updated README, docs, architecture, usage, coverage audit, versions, manifest and release package.

## 1.2.1 — 2026-11-23

Publication-system upgrade after syncing the published GitHub version and auditing latest sources.

- Added AI-use and writing-integrity policy: authorship ban, disclosure, permitted/prohibited uses, confidentiality, AI-tone control, journal policy table and audit.
- Added literature search and citation integrity: source hierarchy, search/screening record, synthesis, reference verification and management.
- Added five-pass proofreading and sentence polish: spelling/terms, grammar, inappropriate words, awkward expression, academic style; numbers/citations/markup.
- Added Perspective/insight writing and Nature section craft: intellectual centre, discovery sequence, abstract/Introduction/Results/Discussion moves and audits.
- Extended reviewer/response guidance with technical-concern taxonomy, severity, forensic consistency and package consistency; extended data/code/materials with mandatory deposition, FAIR, RRIDs and reporting guidelines.
- Added templates: AI disclosure, literature search plan, data/code/materials checklist (14 templates per language).
- Re-polished README (English and Chinese) in a direct human voice with bilingual one-line summaries, new capabilities, AI section and v1.2.1 notes; synchronized the author-published README.
- Integrated independent skills: insight-led-scientific-perspective, literature-review, grammar-checker, polish, writing-beats, plus current Nature/Science/ICMJE/COPE/Elsevier/Springer Nature AI policies and the latest nature-skills upstream (commit c6701db).
- Updated coverage audit, docs, versions, manifest and release package.
- README.md and README.zh-CN.md fully rewritten in natural language following the skill's own rules: human voice, concrete claims, no translationese or AI-tone, and a one-line Chinese summary after each key point.
- Hardened the style ban: template contrast, defensive/self-limiting phrases, AI vocabulary and structural tells are now zero-tolerance. Expanded English/Chinese diagnostics with pattern tables, rewrites and sources; added tools/check_prose_style.py and a CI check; fixed all README hits.

## 1.2.0 — 2026-11-23

Authorship, provenance, citation and license update.

- Author credited as **Chuanyang Liu**. Provenance now states that the system was built from the author's own research projects and long-term conversations with AI coding agents.
- Third-party credit made explicit: integrates and adapts **Nature-skills** by **Yuan Yizhe (袁一哲)**, https://github.com/Yuan1z0825/nature-skills, Apache-2.0; adapted portions retain Apache-2.0 terms.
- Added AUTHORS.md and CITATION.cff. Related paper is in preparation and will be updated; users are asked to cite the paper (when published) and the repository.
- License changed to the NatSci-Writing-skills Non-Commercial License: free to copy, modify and redistribute for non-commercial academic/research/teaching use with attribution; commercial or profit-generating use requires a separate written license. Apache-2.0 portions remain under Apache-2.0 (LICENSES/Apache-2.0.txt).
- README integrated the author-edited version, with bilingual one-line summaries and new author/origin/license/citation sections.
- Skill content is unchanged; versions bumped to 1.2.0 for package consistency.

## 1.1.0 — 2026-11-23

Publication-level coverage upgrade after a full audit against author standards, the latest nature-skills upstream (commit c6701db, 2026-11-22) and Nature/Science requirements.

- New references: editorial-and-submission.md, innovation-and-broad-interest.md, main-text-and-information-architecture.md, statistics-and-reporting-integrity.md, language-and-taste.md, figure-craft-and-information-density.md, plus Chinese editions.
- New templates: cover letter/submission package, innovation canvas, editorial audit, reporting/statistics checklist, figure evidence map.
- SKILL.md now integrates innovation and broad interest, editorial fit, main-text discipline, statistics/reporting integrity, figure evidence architecture, submission package and editorial audit, with expanded final gates.
- Integrated latest nature-skills content: initial submission package and journal fragments; main-text discipline and Nature abstract/introduction/results-discussion guidance; nature-statistics requirements and failure modes; multipanel evidence architecture, Nature figure requirements and vector-schematic rules; Nature data/code/materials requirements; reviewer/response and polishing updates.
- Added bilingual coverage audit (docs/COVERAGE-AUDIT.md and .zh-CN.md), documenting what is integrated, deliberately out of scope and remaining limits.
- Validator now reads VERSION dynamically; docs and manifest updated.
- README rewritten in a direct, human voice with a one-line Chinese summary after each key point and heading, so the core capabilities are visible at a glance.

## 1.0.0 — 2026-11-23

Initial public release of NatSci-Writing-skills.

- Two self-contained skills: natsci-writing (English) and natsci-writing-zh (Chinese), each with SKILL.md, references, templates and tested figure starter code.
- Complete-manuscript production: deliverable modes, confirmation gate, terminology ledger, section playbooks, paper-type playbooks, journal formats, manuscript package, statements and adversarial self-review.
- Figure production: figure contract, archetypes, Python/R backend gate, design system, chart selection, statistics, caption grammar, export and QA, plus the author project figure standards (geometry, gutters, colour audit, structural-figure standard, SEAL per-panel delivery, R50 checklist).
- Revision, formatting and response: reasoning-first polishing, phrasebank, style guardrails, journal-format conversion, point-by-point reviewer response and pre-submission reviewer simulation.
- Corpus-evidence layer: 868 Nature/Science records, 317 full texts, 1,504 parsed figure captions, measured style and caption statistics.
- Package infrastructure: bilingual READMEs, architecture/usage/migration/publishing docs, validator, installer, manifest builder, CI workflow and release checklist.
- License: Apache-2.0, with attribution to adapted open-source nature-skills material in NOTICE.md.
