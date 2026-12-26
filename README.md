# NatSci-Writing-skills  |  A production system for Nature/Science-level papers and figures

**Author:** Chuanyang Liu  |  作者：Chuanyang Liu  
**Version:** 1.5.2.0  |  版本：1.5.2.0  
**Citation:** a related paper is in preparation; please cite it and this repository when you use the skills.  |  引用：相关论文正在准备，使用本技能时请引用该论文与本仓库。

You have data, figures and a claim, and the manuscript still needs an argument that survives review, evidence where readers can find it, figures that carry the paper, a journal format that matches the target, and prose that does not read as generated. This package organises those jobs into one production system for Nature/Science-level work in life science, biotechnology, bioinformatics, AI-for-science, and the mathematical and physical sciences.  |  你手上有数据、图和一个主张，但稿件还需要经得起审稿的论证、读者能找到的证据、能承载论文的图、与目标期刊一致的格式，以及不读起来像生成的文字。本包把这些工作组织成一套针对 Nature/Science 级别稿件的生产系统，覆盖生命科学、生物技术、生物信息学、AI-for-science，以及数理学科。

It is built for complete deliverables: a full manuscript, a full figure set, a complete Perspective, a revision package, or a submission-ready file in the journal's own template.  |  它面向完整交付物：整篇论文、整套图件、完整 Perspective、返修包，或直接装进期刊模板的可投稿文件。

## Who it is for  |  这个 skill 适合谁

Use it when you draft or rebuild a manuscript, prepare figures, write a Nature-style Perspective, revise under review, or convert a draft into a journal-ready package. You bring the science, the data and the decisions; the package supplies the architecture, the registers, the checks and the production workflow.  |  写新稿、重写旧稿、准备结果图、写 Nature 风格 Perspective、返修，或把草稿变成可投稿文件时使用。科学、数据与决定由你提供；包提供结构、语域、检查与成稿流程。

It is made for research groups in life science, biotechnology, bioinformatics, AI-for-science, mathematics and physics, and for authors who want a complete draft with the reasoning kept in the files.  |  面向生命科学、生物技术、生物信息学、AI-for-science、数学与物理的研究组，也面向需要完整草稿、并希望推理过程留在文件里的作者。

## What you get  |  你从中能够得到什么

Two self-contained agent skills, one English and one Chinese. Each has an operating manual, a reference library, working templates, tested Python and R figure starters, and a journal-template folder.  |  中英文各一个自包含技能。每个都带操作手册、参考库、工作模板、已测试的 Python 与 R 绘图脚本，以及期刊模板目录。

Everything runs from the folder: references, templates, journal specs and scripts are local, links are relative, and the package works offline. Copy the folder, load SKILL.md, and work.  |  所有内容都在文件夹里：参考、模板、期刊规格与脚本都在本地，链接使用相对路径，离线可用。复制文件夹、加载 SKILL.md 即可。

| Skill | Language | Version | References | Templates | Folder |
|---|---|---|---|---|---|
| natsci-writing | English | 1.5.2.0 | 44 | 24 | skills/natsci-writing/ |
| natsci-writing-zh | 中文 | 1.5.2.0 | 40 | 20 | skills/natsci-writing-zh/ |

## What it can do  |  Skill 能做什么

### Draft  |  起草

- **Write a complete manuscript.** Title, abstract, introduction, results, discussion, methods, references, legends, statements, supplementary list and change log, in one pass.  |  一次交付整篇：标题、摘要、引言、结果、讨论、方法、参考文献、图注、声明和补充材料清单。
- **Write to a field register.** Life science, AI/computer science, mathematics and physics each have their own evidence unit, verb ceiling, definition duty and assumed reader; the register decides what the sentence may claim.  |  按学科语域写：生命科学、人工智能/计算机、数学、物理各有自己的证据单位、动词上限、定义义务与假定读者；语域决定这句话能主张什么。
- **Write to the author research standard.** Title as a question or a supported insight, four-layer abstract (A1-A4), three-paragraph introduction (I1-I3), Results headings as complete findings and every paragraph supplying background, motivation, design, observation and interpretation; audit with research-story-audit.md and check_research_story.py.  |  按作者研究论文标准写：标题提问或给洞见、四层摘要 A1–A4、三段引言 I1–I3、结果标题写完整发现、每段独立给出背景/动机/设计/观察/解释；用审计表与结构检查工具复核。
- **Follow the production playbook.** Six gated stages take one claim to a submitted file: claim, evidence map, outline, paragraph contracts, sentence pass, assembly and adversarial read.  |  按生产剧本走：从一条主张到可投文件，六道门依次是主张、证据表、提纲、段落契约、句子层、组装与对抗式通读。
- **Produce a Nature Perspective.** Six-section architecture, evidence ledger, full paragraphs, key-sentence bolding, three conceptual figures plus a box, a bilingual manuscript and a journal-formatted package.  |  写完整 Perspective：六节结构、证据台账、整段正文、关键句加粗、三幅概念图加一个 Box、中英双语与期刊格式。
- **Write a field-level theory Perspective.** State which design decisions a theory informs and which relation supports the judgement. The SynBioMath example traces the authorized abstract storyline through cellular task, parts, assembled circuit, chassis and measured output; it separates comparable measurements, assembly prediction and portability, and sets falsifiable evidence requirements for geometric and decision claims. [English guide](skills/natsci-writing/references/nature-perspective-production.md)  |  **撰写学科级理论 Perspective。** 说明理论适用于哪类设计决策，哪条关系支持这个判断。SynBioMath 示例按授予的修订范围，把摘要主线贯穿细胞任务、元件、组装线路、底盘和实测输出；区分测量可比性、组装预测、可移植性，并为几何与决策主张规定可证伪证据。[中文写作与审读示例](skills/natsci-writing-zh/references/nature-perspective-production-zh.md)

### Assemble and format  |  组装与排版

- **Fill the journal template.** Nature and Science specs ship with the package: page, margins, type, spacing, continuous line numbers, section order, abstract range, reference cap and style.  |  直接装进期刊模板：Nature 与 Science 规格随包提供，含页面、边距、字体、行距、连续行号、章节顺序、摘要区间、参考文献上限与风格。
- **Verify the output.** A checker reads the produced .docx and reports page size, margins, line numbering, fonts, spacing, section order, citation superscripts and counts.  |  校验产物：检查器读取生成的 .docx，报告页面、边距、行号、字体、行距、章节顺序、上标引用与计数。
- **Use the publisher's own file when you have it.** The importer lists the official pages, records the sha256 of your browser download and hands the file to the assembler.  |  有官方模板时优先用：导入器列出官方页面，记录你在浏览器下载文件的 sha256，再交给组装器。

### Audit  |  审查

- **Judge editorial fit.** Test originality, importance, broad interest, technical soundness and readability before submission, then answer why this, why now and why readers outside the field should care.  |  投稿前检查原创性、重要性、跨领域兴趣、技术可靠性和可读性，再回答为什么做这个、为什么现在做、为什么领域外也关心。
- **Audit statistics and integrity.** Independent unit, replication, exact n and P values, Reporting Summary, image integrity, data/code/materials statements.  |  检查独立实验单位、重复、精确 n 与 P、Reporting Summary、图像诚信、数据/代码/材料声明。
- **Remove AI tone, measurably.** Two tiers of English lexicon, ten sentence shapes, a Chinese whitelist of eleven rules and five translationese structures, plus rhythm metrics and a gate command.  |  可度量的去 AI 腔：英文两级词表与十种句式，中文十一条规则与五类翻译腔的白名单，外加节奏度量与门禁命令。
- **Check defensive writing.** One limitation paragraph, no abstract caveat, and every hedge passing a deletion test; rhetorical hedging goes, epistemic calibration stays.  |  检查防御性写作：全文一段局限、摘要不留 caveat，每处限定过删除测试；修辞性减弱删掉，认识论校准保留。
- **Audit Chinese expression by part of speech.** A six-lesson method: map who does what and what each modifier attaches to, read both senses, route the doubt to the matching lesson, and return the smallest repair that keeps the meaning.  |  按词性审中文表达：六课法——先划谁做什么、每个修饰接回哪里，再试读字面与上下文两义，把疑点落到对应一课，最后给保留原意的最小改法。
- **Catch the defect classes too.** Verb weakening, 的 chains, preposition frames, broken clauses and collocation are the quick checklist inside the same reference.  |  病征清单仍在同一参考文件里：动词弱化、“的”字链、介词框架、成分残缺与搭配。
- **Review like a Nature referee.** Twelve concern axes with observed frequencies, a severity model, reviewer sets matched to the paper's fingerprint, and a four-part report (editor letter, reviewers with roles and confidence, synthesis, task table).  |  像 Nature 审稿人一样审：十二类关注轴与实测频次、严重度模型、按论文指纹配审稿人、四段式报告（编辑信、带角色与置信度的审稿人、综合、任务表）。
- **Respond with an auditable table.** Twenty-one response strategies, eight statuses and a revision task table that separates what changed in the manuscript from what was only written in the letter.  |  用可核对的表回复：二十一种策略、八种状态、修订任务表，把“稿子里真改了”和“只在信里写了”分开。
- **Audit AI writing and AI-assisted figures.** Disclosure, provenance, synthetic-image bans, licensing and the AI negative checklist.  |  检查 AI 写作与 AI 辅助图件：披露、溯源、合成图像禁令、许可与负面清单。

### Revise and submit  |  修改与投稿

- **Revise and polish.** Fix the argument, then the sentences; remove AI tone and translationese; mark changes in English and Chinese.  |  先修论证再修句子；去掉 AI 腔与翻译腔；中英对照标出改动。
- **Edit with author-text fidelity.** Light polish, author-faithful expansion, translation or tracked revision; preserve claim order and wording, mark changes and keep the source untouched.  |  做轻度润色、基于作者语言的忠实扩写、翻译或修订模式；保留断言顺序与措辞，标出改动，源文件不动。
- **Respond to reviewers.** Point-by-point letter, comment tracker, action mapping, tone control and change checklist.  |  逐条回复、意见跟踪表、动作映射、语气控制与修改清单。

## What makes it different  |  它和普通写作提示词有什么不同

- **Argument before prose.** Every task starts from the claim, the evidence chain and the figure-level conclusion; sentences come after those decisions.  |  先定主张、证据链与图级结论，再动句子。
- **An evidence ledger.** Each claim carries its status: established, definitional, model-dependent, hypothesis or prospective experiment.  |  每条断言标明状态：已确立、定义性、模型依赖、假说或前瞻实验。
- **Registers, not one voice.** The same sentence can be careful in biology and empty in mathematics; the register decides the evidence unit, the verb ceiling and what must be defined.  |  分语域，不套一种腔：同一句话在生物里谨慎、在数学里可能空洞；语域决定证据单位、动词上限与必须先定义的内容。
- **A measured style gate.** The checker scans template contrast, defensive language, AI lexicon, translationese and rhythm; CI runs it on both READMEs.  |  可度量的文风门：检查器扫描模板对立、防御性表达、AI 词表、翻译腔与节奏；CI 会检查中英 README。
- **Whitelist editing.** The Chinese rule set changes only sentences that hit a listed trigger, preserves information and structure, and refuses to “fix” things that were never tells.  |  白名单改写：中文规则只改命中列出触发的句子，保持信息与结构，拒绝去“修”本来不是标记的东西。
- **AI negative lists.** Text, citations, data and images have explicit banned patterns, so the final audit checks behaviour, not only tone.  |  文字、引文、数据与图像都有明确禁用项，终检查行为，不只看语气。
- **Author fidelity.** Light polish preserves claim order and wording; tracked revisions work on a copy and leave the source untouched.  |  轻度润色保留断言顺序与措辞；修订模式在副本上操作，源文件不动。

## How it works  |  背后的做法

Top-journal papers stumble in three places: the argument is thin, the evidence sits in the wrong place, or the prose and figures keep a busy reader from seeing why it matters.  |  顶刊稿子常见三类问题：论证单薄、证据放错位置、文字与图让忙碌的读者看不出重点。

The workflow runs six gates in order: assembly, format, prose, claims and statistics, figures, and the submission package. The four traditional gates sit inside them: editorial fit before drafting, main-text discipline while drafting, reporting integrity before submission, and point-by-point response after review.  |  流程按顺序跑六道门：组装、格式、文字、主张与统计、图件、投稿包。四道传统关口嵌在其中：动笔前查编辑契合，写作中管正文纪律，投稿前查报告诚信，返修时做逐点回复。

Each gate has a concrete output: a canvas, a claim table, a figure contract, a reporting checklist, a build report or a response tracker. The point is to make the next decision visible.  |  每道门都有具体产出：创新画布、断言表、图件合同、报告检查表、构建报告或回复跟踪表。每一步都让下一个决定可见。

## AI use and integrity  |  AI 使用底线

AI can help with language editing, structure, literature triage, formatting, code and figure layout. Authorship belongs to humans, and the authors remain responsible for every claim, citation, number, image and permission.  |  AI 可以辅助语言编辑、结构梳理、文献初筛、格式处理、写代码与调图件布局。署名作者必须是人，每条结论、引文、数字、图像与许可由作者负责。

Keep unpublished, confidential, peer-review and patient material in controlled environments. Data, research images, references, statistics and approvals remain author-verified. Treat AI-suggested references as leads and verify each one.  |  未发表、机密、审稿中的材料与患者数据留在受控环境。数据、研究图像、参考文献、统计与批件都由作者核实。AI 推荐的文献逐条核对。

When the target journal requires disclosure, state the tool, the task, the sections affected and how the output was checked.  |  目标期刊要求披露时，写清工具、任务、涉及章节与核验过程。

Full policy table, 2026 updates, AI-writing negative list and audit: references/ai-use-and-writing-integrity.md; record template: assets/templates/ai-disclosure.md. Policies change; check the target journal before submission.  |  完整政策表、2026 更新、AI 写作负面清单与审计见 references/ai-use-and-writing-integrity.md；记录模板见 assets/templates/ai-disclosure.md。政策会变，投稿前按目标期刊核对。

AI-assisted figures follow a separate policy. Data figures come from real data and code; conceptual schematics, graphical abstracts and covers need journal permission, disclosure, human verification and a provenance record.  |  AI 辅助图件走独立政策。数据图用真实数据与代码；概念示意图、图形摘要与封面需要期刊许可、披露、人工核验与溯源记录。

Figure policy and provenance: references/ai-figures-and-visual-integrity.md; templates: ai-image-provenance-record.md and ai-negative-checklist.md.  |  图件政策与溯源见 references/ai-figures-and-visual-integrity.md；模板见 ai-image-provenance-record.md 与 ai-negative-checklist.md。

## Quick start  |  快速开始

1. Copy one or both skill folders into your agent's skills directory, with references/ and assets/.  |  把一个或两个技能目录复制到 agent 的 skills 目录，references/ 与 assets/ 一起带上。
2. Refresh the catalog.  |  刷新技能目录。
3. Ask for the outcome: “write the complete paper”, “write it in the Nature template”, or “remove the AI tone and show the gate”.  |  直接说结果，例如“写完整论文”“按 Nature 模板排版”“去 AI 腔并跑门禁”。

~~~bash
python tools/install.py --target ~/.agents/skills --skills both --dry-run
python tools/install.py --target ~/.agents/skills --skills both
~~~

Five ways to start:

- “Use natsci-writing-zh. Turn these data and figures into a complete Nature paper, list what is missing, and run the six gates.”  |  把这些数据与图写成完整 Nature 论文，列出缺什么，并跑六道门。
- “Use natsci-writing. Write this as a mathematics paper: definitions first, theorem, proof, no promotional adjectives.”  |  按数学论文写：先定义、再定理、再证明，不用评价性形容词。
- “Use natsci-writing. Assemble draft.md into the Nature template and pass the format checker.”  |  把 draft.md 装进 Nature 模板并通过格式检查。
- “Use natsci-writing. Remove the AI tone with the whitelist and show me the gate report.”  |  用白名单去 AI 腔，并把门禁报告给我。
- “Use natsci-writing. Verify every citation and the AI disclosure before I submit.”  |  投稿前核对每条引文与 AI 披露。

## What is inside  |  包里有什么

- **SKILL.md**: the operating manual with modes, standards, routing, registers and release gates (22 sections).  |  操作手册，写清交付模式、标准、路由、语域与发布门槛（22 节）。
- **references/**: 44 English and 44 Chinese files covering editorial fit, innovation, main-text discipline, statistics, language taste, AI integrity, literature and citation, proofreading, Nature section craft, Perspective production, defensive writing, journal templates and assembly, results architecture and heading language, AI tone, discipline registers, the writing playbook, figure craft and project figure standards.  |  38 个英文、40 个中文参考文件，覆盖编辑契合、创新、正文纪律、统计、语言品味、AI 诚信、文献与引用、校对、Nature 章节写法、Perspective 生产、防御性写作、期刊模板与组装、结果章结构与标题语言、AI 腔、学科语域、写作剧本、图件技艺与项目图件规范。
- **assets/templates/**: 24 working templates covering manuscript outline, figure contract, caption, response letter, data statements, terminology ledger, cover letter, innovation canvas, editorial audit, reporting checklist, figure evidence map, AI disclosure, search plan, delivery checklist, Perspective outline, editing log, conceptual-figure brief, AI-image provenance, AI negative checklist, the AI-tone prompt pack, the POS-expression audit worksheet, the review report, the revision task table and the research-story audit.  |  20 个工作模板，覆盖论文提纲、图件合同、图注、回复信、数据声明、术语表、投稿信、创新画布、编辑审核、报告检查、图件证据地图、AI 披露、检索计划、交付清单、Perspective 提纲、编辑记录、概念图设计单、AI 图像溯源、AI 负面清单与去 AI 腔提示词包。
- **assets/journal-templates/**: Nature and Science specs, generated .docx/.tex templates, the official-template importer notes and the source registry.  |  期刊模板目录：Nature 与 Science 规格、生成的 .docx/.tex 模板、官方模板导入说明与来源登记。
- **assets/code/**: tested Python and R starters that draw a three-panel figure and export SVG/PDF/600-dpi raster.  |  已测试的 Python 与 R 脚本，能画三联图并导出 SVG/PDF/600 dpi 图。
- **tools/**: validator, prose-style checker with metrics and gates, installer, manifest builder, journal template generator, manuscript assembler, format checker, template importer and CI.  |  校验器、带度量与门禁的文风检查器、安装器、manifest 生成器、期刊模板生成器、稿件组装器、格式检查器、模板导入器与 CI。
- **docs/**: architecture, usage, migration, publishing and the coverage audit.  |  架构、使用、迁移、发布与覆盖审计。

## Repository layout  |  目录结构

~~~
NatSci-Writing-skills/
├── README.md / README.zh-CN.md
├── CHANGELOG.md / VERSION / LICENSE / NOTICE.md / AUTHORS.md / CITATION.cff
├── manifest.json
├── docs/            architecture, usage, migration, publishing, coverage audit
├── examples/        prompts and a runnable journal demo
├── tools/           validate, prose check, install, manifest, journal tools
├── .github/         CI validation workflow
└── skills/
    ├── natsci-writing/       SKILL.md, references/, assets/ (templates, code, journal-templates)
    └── natsci-writing-zh/    same structure in Chinese
~~~

Each skill is self-contained. Keep references/ and assets/ next to SKILL.md.  |  每个技能自包含；复制时带上 references/ 与 assets/。

## Verify  |  校验

~~~bash
python tools/validate_package.py --strict
python tools/check_prose_style.py README.md README.zh-CN.md --fail-on error
python tools/check_prose_style.py draft.md --gate
python tools/build_manuscript.py draft.md --journal nature --out build/draft.docx
python tools/check_journal_format.py build/draft.docx --journal nature
python tools/build_manifest.py --check
~~~

The validator checks frontmatter, names, versions, companion links, reference links, absolute paths, stale names, assets and package documents, using only the Python standard library.  |  校验器检查 frontmatter、名称、版本、companion、参考链接、绝对路径、旧名称、资产与包文档，只用 Python 标准库。

The prose checker reports template contrast, defensive phrases, AI lexicon, translationese, rhythm metrics and a gate verdict; the journal checker reports page, margins, line numbers, fonts, spacing, section order and counts.  |  文风检查器报告模板对立、防御性表达、AI 词表、翻译腔、节奏度量与门禁结论；期刊检查器报告页面、边距、行号、字体、行距、章节顺序与计数。

## Coverage and limits  |  覆盖与边界

A layer-by-layer audit against the author's standards, the nature-skills upstream (commit c6701db), Nature/Science requirements, journal AI policies and independent writing skills is in docs/COVERAGE-AUDIT.md.  |  逐层对照作者标准、nature-skills 上游（提交 c6701db）、Nature/Science 要求、期刊 AI 政策与独立写作 skill，结果在 docs/COVERAGE-AUDIT.md。

The journal specs are compiled from published requirements and cross-checked; publishers change them. Re-verify at submission and update the spec; leave the manuscript as the science wrote it.  |  期刊规格由公开要求编译并交叉核对，出版社会改；投稿前重新核对并更新规格，不要手改稿件去凑格式。

Field- or workflow-specific modules such as paper-to-patent, paper-to-PPT, paper reader, experiment log and downloader are separate installs.  |  论文转专利、转 PPT、reader、实验日志、下载器这类外围模块单独安装，写作与图件主线保持集中。

## Version, license, provenance and citation  |  版本、许可、来源与引用

Current version: 1.5.2.0 (2026-12-12).  |  当前版本 1.5.2.0（2026-12-05），版本记录见 CHANGELOG.md。

**License:** source-available and free for non-commercial academic, research and teaching use; copy, modify and redistribute with attribution. Commercial or profit-generating use requires a separate written license. See LICENSE.  |  源码可用，非商业的学术、科研与教学用途免费；可以复制、修改、再分发，需要署名。商业或盈利性用途需要单独书面许可，详见 LICENSE。

**Author and origin:** Chuanyang Liu; built from the author's own research projects and long-term conversations with AI coding agents.  |  作者 Chuanyang Liu；系统由作者自己的科研课题与长期与 AI 编程助手的对话建立。

**Third-party:** adapts nature-skills by Yuan Yizhe (袁一哲), https://github.com/Yuan1z0825/nature-skills, Apache-2.0; the anti-defensive-writing skill by Adkid-Zephyr, https://github.com/Adkid-Zephyr/anti-defensive-writing-Skill, MIT; and lieflat-less-ai-tone by linhucong814-cyber, https://github.com/linhucong814-cyber/lieflat-less-ai-tone, MIT. Adapted portions keep their original terms. See NOTICE.md and LICENSES/.  |  改编袁一哲的 nature-skills（Apache-2.0）、Adkid-Zephyr 的 anti-defensive-writing（MIT）、linhucong814-cyber 的 lieflat-less-ai-tone（MIT）；改编部分保留原条款，详见 NOTICE.md 与 LICENSES/。

## Citation  |  引用

Citation metadata is in CITATION.cff.  |  引用元数据在 CITATION.cff。

## Contributing  |  贡献

Run python tools/validate_package.py --strict and python tools/check_prose_style.py, update CHANGELOG.md and manifest.json, keep relative links, and add only public data and verified citations.  |  提交前跑严格校验与文风检查，更新 CHANGELOG.md 与 manifest.json，保持相对链接，只加入公开数据与已核实引文。
