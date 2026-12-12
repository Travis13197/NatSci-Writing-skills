# NatSci-Writing-skills v1.4.0.0

Peer review, response and polish.

## New

- **peer-review-and-response.md / -zh**: twelve concern axes with frequencies from 1,287 Nature Peer Review Files; severity assigned per manuscript (major, minor-major, minor); reviewer sets by fingerprint (wet-lab 3, cohort + ML 5, data + tool 4, review 2, mixed 4-5); the four-part report; twenty-one response strategies in three groups; eight statuses; the revision loop and the polish loop.
- **review-report.md** (both languages): editor letter, reviewer blocks with role and confidence, synthesis table, task table.
- **revision-task-table.md** (both languages): strategies, statuses and the location discipline that separates DONE from DRAFTED.
- **tools/review_scaffold.py**: manuscript mode prints the reviewer set and a per-role scaffold; comments mode assigns axes and builds the task table.

## Changed

- **SKILL section 24 / 二十四**: evidence anchoring, smallest-move rule, self-review before submission, polish order (argument, grammar, tone, format).
- Counts: 42 English and 42 Chinese references, 23 templates per language.

## Verification

- `python tools/validate_package.py --strict`: PASS.
- Scaffold tool tested on examples/journal-demo/nature-demo.md: detected ML + clinical + data-resource + review-theory, selected the 5-reviewer clinical+ML set.
- Comment classifier tested on five reviewer comments: experimental-design, figures-and-tables, claim-moderation, reproducibility and statistical-rigor all assigned correctly.
