# Changelog

## 1.5.2.0 — 2026-12-26

- Author research standard: research-story-contract.md, author-release-checks.md, research-story-audit.md, check_research_story.py; author revisions of results-heading-language, results-architecture, nature-section-craft, manuscript-production, manuscript-outline, editorial-audit; SKILL author block and sections 19/20.

## 1.5.0.0 — 2026-12-12

- chinese-pos-expression-audit.md rewritten to the six-lesson method: five steps, six lessons, five argument checks, output format; section 23 rewritten.
- The defect checklist remains; the worksheet now carries the relation map and the routing table.

## 1.4.0.0 — 2026-12-12

- Added references/peer-review-and-response.md: twelve axes, severity per manuscript, reviewer sets, four-part report, twenty-one strategies, eight statuses, revision and polish loops; section 24.
- Added templates review-report.md and revision-task-table.md, and tools/review_scaffold.py.

## 1.3.0.0 — 2026-12-12

- Added references/chinese-pos-expression-audit.md: seven classes of Chinese POS and expression defects, a twelve-step audit, and the machine-versus-judgement split, with Chinese examples.
- Added assets/templates/pos-expression-audit-worksheet.md and section 23.

## 1.2.9.6 — 2026-12-05

- Added §13.3B, which starts from the target cell task and distinguishes molecular identity, model coordinates, biological state, readout and task score. A symbolic two-time reporter links same-unit pairing to success and derives an information-limited error bound. Independent observations assess predictive performance.
- Specified versioned virtual-part queries, typed state interfaces, circuit–host attribution in both directions, constrained target-backward design, level-specific evidence and matched-budget comparisons with group holdouts. Linked §§4.0 and 4.4 to the new guidance.

## 1.2.9.5 — 2026-12-02

Added the sentence-level author-comment check to the main abstract playbook (§4.0), including biological referents, scope, design decisions and the distinction between performance bounds and statistical confidence.

## 1.2.9.4 — 2026-12-02

- Substantive abstract feedback now triggers an authorized whole-manuscript trace and repair. The synthetic-biology argument separates measurement comparability, assembly prediction and portability, and credits existing quantitative evidence across conditions and combinations.
- Added testable geometry criteria and kept representation coordinates distinct from physical states, observables and engineering tasks. Prediction does not establish a physical manifold.
- Distinguished falsifiable design, shaping and connection claims; theorem/corollary, hypothesis, published measurement and decision validation; and error bound, equivalence and target attainment. Standardization stays within validated domains.
- Added high-level symbolic and ordinary reporter examples without operational detail. Updated the English Perspective reference, playbook, skill entry point and package release metadata in sync with Chinese.

## 1.2.9.3 — 2026-12-01

- Added guidance for field-level theory Perspectives. The SynBioMath example preserves the author's name, defines the design problem and follows gene switches through molecular assembly and circuits to devices and systems within scope.
- Distinguished Boolean logic from ODE dynamics and connected formal relations to biological mechanisms, design choices and testable predictions. Paired examples and a reader-retell check trace the abstract's contribution through the headings, figures and outlook.
- Scoped the headline-number rule to empirical comparisons. Theory claims trace to definitions, assumptions and deductions. Defined scientific predicates and justified necessary conditions retain their meaning.
- Aligned the English and Chinese playbooks, discipline registers, writing prompts, defensive-writing guidance, Perspective outlines, entry points and standalone version metadata.

## 1.2.9.2 — 2026-11-30

- Release metadata aligned with the Chinese companion, which adds a semantic review for interdisciplinary manuscripts.

## 1.2.9.1 — 2026-11-30

- README-level release: no reference changes; version files and frontmatter aligned at 1.2.9.1.

## 1.2.9.0 — 2026-11-30

- Added references/discipline-registers.md (AI/CS, life sciences, mathematics, physics: evidence unit, verb ceiling, definition duty, failure modes, before/after) and references/paper-writing-playbook.md (six gated stages, failure taxonomy, director prompt), plus section 22.
- ai-tone-control.md adds the community tells that survive scrutiny and a "not tells" list that must not be edited away.

## 1.2.8.6 — 2026-11-30

- ai-tone-control.md gains the Kobak et al. biomedical-abstract measurements, the model-generation drift caveat, five new sentence shapes and twelve-plus-twelve prompt lists.
- check_prose_style.py adds additive-chain, unsourced-attribution and era-filler rules plus a dangling -ing advisory.

## 1.2.8.5 — 2026-11-30

- Added references/ai-tone-control.md (English AI-tone catalogue, two lexicon tiers, ten sentence shapes, academic tells, prompts) and section 21.
- Added assets/templates/ai-tone-prompt-pack.md (negative block, positive block, revision prompt, acceptance).
- check_prose_style.py gains the locatable English subset (meta-openers, aim sentences, "This underscores", empty intensifiers) and reports 顿号 density.

## 1.2.8.3 — 2026-11-27

- Documentation sync: architecture and coverage docs describe the 1.2.7.0-1.2.8.2 layers and the journal tooling.
- Version files aligned.

## 1.2.8.2 — 2026-11-27

- Added references/results-architecture.md: six-move Results narrative (existence, mechanism, diversity, coverage, origin, boundary), a five-function paragraph contract, and a ban on opening Results with software or an analysis inventory.
- Added section 20; the Results heading limit moved from 40 characters / eight words to 60 characters / twelve words, so completeness outranks brevity.
- Corrected the changelog header position.

## 1.2.8.1 — 2026-11-27

- Added references/results-heading-language.md: object/process/finding rule, parallelism, no metaphor, no undefined local shorthand, no verb-only slogan, no first-person opener, evidence matching and an audit procedure.
- Added section 19: heading language is a named audit item separate from prose.

## 1.2.8.0 — 2026-11-26

- Added references/journal-templates-and-assembly.md and section 18: journal specs, generated and official templates, assembly, format checking and the six-gate submission order (Nature default, Science second).
- New tooling: make_journal_template.py, build_manuscript.py, check_journal_format.py, fetch_journal_templates.py, journal_spec.py, journal_template_sources.json; specs and generated templates under assets/journal-templates/.
- Examples under examples/journal-demo/ for both journals.

## 1.2.7.0 — 2026-11-25

- Added references/defensive-writing-and-argument-selection.md: press-release principle, argument selection, experiment duties, per-section defensive audit, rhetorical-hedging versus epistemic-calibration boundary, seven-pass revision protocol and measured gates.
- Added section 17 (defensive-writing control and AI-prose gates) and a defensive-argument bullet in the final check; section 3 now links the new reference.
- writing-diagnostics section 4A adds structure-level AI tells and their metrics.
- tools/check_prose_style.py gains defensive/AI rule families plus --metrics and --gate.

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
review where valid plates still read as sparse.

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

## 1.2.6.6 — 2026-11-24

- Projection panels cover the full data extent with zero clipped points.
- Equal x/y unit length for PCA/t-SNE/UMAP projections.
- Cartoon/ribbon required for fold evidence; 20% background transparency.
- Structure label bands at 10 pt equivalent, never over molecule ink.
- Pre-render structure-file gate for element columns, guide atoms and FASTA.
- Bold argument-carrying claims in HTML reports.
- Raster figure display with separate SVG/PDF links and rendered-page check.

## 1.2.6.4 — 2026-11-24

- Use standard stars inside figures and exact q values in captions/source tables.
- Prefer horizontal header legends and compact state-transition labels.
- Add CI bands and representative significance markers on effect curves.

## 1.2.6.3 — 2026-11-24

- Added hard legend–data separation and compact direct-label fallbacks.
- Protected axis titles during tick thinning and added tick-completeness audits.
- Added dynamic panel headers, range headroom and real-comparison significance
  rules for bars, boxes, violins and forest plots.
- Added release regressions for `legend_data_occlusions`,
  `axis_tick_completeness`, final panel scaling and significance provenance.

## 1.2.6.2 — 2026-11-24

- Added final HTML effective-font and fixed physical-canvas regressions.

