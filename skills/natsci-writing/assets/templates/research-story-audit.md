# Research story audit | 研究论文结构审查

Use this worksheet outside the manuscript. One row should represent one paragraph or one intentional sentence block.

## 1. Title decision

- Target journal / article type:
- Chosen title:
- Title question or finding:
- Concrete system / population:
- Measured relationship or outcome:
- Evidence paragraph that answers the title:
- Scope word retained:
- Technical terms removed from hook:
- Premise verified, especially for question titles:
- Alternative title considered and rejected because:

## 2. One-sentence argument

In [system/problem], we show [specific advance] using [discriminating comparison], supported by [decisive evidence], with [condition and boundary].

## 3. Abstract four-layer audit

| Layer | Required function | Sentence(s) | Evidence / decision |
|---|---|---|---|
| A1 | Background, stakes, exact unresolved question | | |
| A2 | Core insight or hypothesis and design derived from it | | |
| A3 | Two or three decisive result sentences, usually one or two quantitative anchors | | |
| A4 | Answer to A1 and concrete field consequence | | |

Checks

- The abstract is one continuous argument in the journal’s required format.
- The background premise and gap are true for the stated system.
- Numerators, denominators, units and model status are explicit.
- The abstract does not introduce a mechanism, result, limitation or generalisation absent from the main text.
- The last sentence changes a decision or measurement within the supported scope.

## 4. Introduction three-paragraph audit

| Paragraph | Job | Exact gap or proposition | Results answer | Status |
|---|---|---|---|---|
| I1 | Stakes, phenomenon, prior work, unresolved relation | | | |
| I2 | Source of new perspective and why the comparison is now possible | | | |
| I3 | Core insight / hypothesis, design, decisive evaluation, scope | | | |

Checks

- I1 ends in a scientific unknown, not the absence of a method.
- I2 explains the intellectual source of the opportunity and cites its closest work.
- I3 gives no detailed results, P values or section inventory.
- Every central question has a Results answer.

## 5. Results paragraph audit

| Results subsection | Paragraph | B background | Q motivation / discriminator | D design / comparator | O observation / denominator | I interpretation / boundary | Pass |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

B names the concrete prior observation, ambiguity or assumption. Q states why this comparison is needed and what alternative it separates. D names the varied condition, unit and control. O reports the observed direction, magnitude, uncertainty or deterministic status. I states what the result establishes and where the inference stops. These functions can share sentences, but none can be outsourced to the heading or another paragraph.

Heading checks

- Object / population named.
- Process or outcome measured.
- Predicate and direction supported.
- Condition, comparator or scope included where needed.
- No method inventory, undefined abbreviation, metaphor, slogan or unsupported causal verb.
- The heading remains intelligible if the figure is removed.
- Check direction, timing and estimand separately. Between-group differences are not longitudinal changes. A difference of medians is not a median of paired differences. If only a magnitude is given, do not invent a direction. Never label an unmeasured endpoint as unchanged.
- Compare the target unit in every language. 中文特别复核“低于”与“降低”、“未见记录”与“没有发生”、“配对差中位数”与“中位数之差”。
- Check the actual title text, not a placeholder such as “题名”. Keep one costly number once in the abstract. Avoid packing repeated sample sizes or multiple times into a single nominal anchor.

## 6. Discussion synthesis

- Central advance in one sentence:
- Strongest competing explanation:
- Evidence that separates or fails to separate it:
- Relation to closest prior work:
- Consequential conditions beside their claims and implications in Discussion:
- Concrete next measurement or experiment:

## 7. Evidence map and author inputs

| Claim | Source | Strength | Independent unit / denominator | Boundary | Missing input |
|---|---|---|---|---|---|
| | | | | | |

- [ ] Author facts and approvals
- [ ] Software / data / checkpoint access
- [ ] Permissions and licences
- [ ] Ethics or institutional determination
- [ ] Funding and competing interests
- [ ] AI-use record and author verification

## 8. Final verdict

- [ ] The title is attractive because it makes a reader question or learn a specific relationship.
- [ ] The abstract has A1–A4 and one answerable chain.
- [ ] The Introduction has I1–I3 and no early results.
- [ ] Every Results paragraph has B/Q/D/O/I.
- [ ] Figures are reused or produced only with authorisation and source evidence.
- [ ] The main finding has the right evidence and condition. Quantitative evidence includes units, denominator and uncertainty; qualitative work is never assigned invented numbers.
- [ ] Unresolved gaps are marked outside the prose or at the exact affected claim.
- Verdict: ready / ready with author checks / blocked

## 9. Optional structural check for Markdown | 双语检查

Run with Python 3.10+ (no dependencies):

    python tools/check_research_story.py article.md --map map.json --journal ncomms --strict

For other journals omit --journal. Use the Markdown heading levels # title, ## Abstract / Introduction / Results / Discussion / Methods (also 摘要、引言、结果、讨论、方法), ### finding. Separate paragraphs by blank lines. Count sentences with the script's sentences() function, checking any abbreviations manually. If using --map, supply one JSON file per manuscript. The following is a schema illustration; replace all locators and excerpts with actual text. Use consecutive sentence numbers starting at 1. Compute draft_sha256 over the UTF-8 source after removing a BOM and normalising newlines to LF. Add one record per Results paragraph in reading order. A clause can do two jobs. The script checks only whether an excerpt occurs within that paragraph, not whether it proves a claim. Report unresolved author fields separately. A clean structure report is not submission clearance.

    {"draft_sha256":"...","title_result_line":31,"layers":{"A1":[1,2],"A2":[3,4],"A3":[5,6,7],"A4":[8,9]},"introduction_roles":["origin and gap","new discriminator","proposition and design"],"numeric_anchors":["42%"],"anchor_evidence":[{"token":"42%","cohort":"which cohort","estimand":"observed fraction with denominator","source":"Table 1","assumptions":"selection and scope"}],"numeric_review":"numbers in a proper name are not effect estimates","paragraphs":[{"line":31,"heading":"Exact heading","B":"context","Q":"why","D":"comparison","O":"observation","I":"interpretation","source":"Table 1"}]}

The example is a schema only. Replace every field. Read references/author-release-checks.md. Make separate English and Chinese maps and use each draft’s own sentence positions. Inspect named identifiers such as study numbers separately from the numerical result anchors.
