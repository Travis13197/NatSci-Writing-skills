# NatSci-Writing-skills ｜ Nature/Science 级别论文与图件生产系统

**作者：** Chuanyang Liu  
**版本：** 1.5.2.0  
**引用：** 相关论文正在准备，使用本技能时请引用该论文与本仓库。

你有数据、图和一条主张，稿件还需要经得起审稿的论证、读者能找到的证据、能承载论文的图、与目标期刊一致的格式，以及不读起来像生成的文字。本包把这些工作组织成一套面向 Nature/Science 级别稿件的生产系统，覆盖生命科学、生物技术、生物信息学、AI-for-science，以及数学与物理。

它面向完整交付物：整篇论文、整套图件、完整 Perspective、返修包，或直接装进期刊模板的可投稿文件。

## 这个技能适合谁

写新稿、重写旧稿、准备结果图、写 Nature 风格 Perspective、返修，或把草稿变成可投稿文件时使用。科学、数据与决定由你提供；包提供结构、语域、检查与成稿流程。

面向生命科学、生物技术、生物信息学、AI-for-science、数学与物理的研究组，也面向需要完整草稿、并希望推理过程留在文件里的作者。

## 你从中能够得到什么

中英文各一个自包含技能。每个都带操作手册、参考库、工作模板、已测试的 Python 与 R 绘图脚本，以及期刊模板目录。

所有内容都在文件夹里：参考、模板、期刊规格与脚本都在本地，链接使用相对路径，离线可用。复制文件夹、加载 SKILL.md 即可。

| 技能 | 语言 | 版本 | 参考文件 | 模板 | 目录 |
|---|---|---|---|---|---|
| natsci-writing | 英文 | 1.5.2.0 | 44 | 24 | skills/natsci-writing/ |
| natsci-writing-zh | 中文 | 1.5.2.0 | 44 | 24 | skills/natsci-writing-zh/ |

## 能做什么

### 起草

- **一次交付整篇**：标题、摘要、引言、结果、讨论、方法、参考文献、图注、声明和补充材料清单。
- **按学科语域写**：生命科学、人工智能/计算机、数学、物理各有自己的证据单位、动词上限、定义义务与假定读者；语域决定这句话能主张什么。
- **按作者研究论文标准写**：标题提问或给洞见、四层摘要 A1–A4、三段引言 I1–I3、结果标题写完整发现、每段独立给出背景/动机/设计/观察/解释；用审计表与结构检查工具复核。
- **按生产剧本走**：从一条主张到可投文件，六道门依次是主张、证据表、提纲、段落契约、句子层、组装与对抗式通读。
- **写完整 Perspective**：六节结构、证据台账、整段正文、关键句加粗、三幅概念图加一个 Box、中英双语与期刊格式。
- **撰写学科级理论 Perspective。** 说明理论适用于哪类设计决策，哪条关系支持这个判断。SynBioMath 示例沿“细胞任务 → 元件 → 组装线路 → 底盘 → 实测输出”追踪摘要主线，并按作者授权修复受影响正文。分别检验测量可比性、组装预测和底盘迁移。几何主张须预设基线与可推翻结果。[中文写作与审读示例](skills/natsci-writing-zh/references/nature-perspective-production-zh.md)

### 组装与排版

- **直接装进期刊模板**：Nature 与 Science 规格随包提供，含页面、边距、字体、行距、连续行号、章节顺序、摘要区间、参考文献上限与风格。
- **校验产物**：检查器读取生成的 .docx，报告页面、边距、行号、字体、行距、章节顺序、上标引用与计数。
- **有官方模板时优先用**：导入器列出官方页面，记录你在浏览器下载文件的 sha256，再交给组装器。

### 审查

- **编辑契合度**：投稿前检查原创性、重要性、跨领域兴趣、技术可靠性与可读性，再回答为什么做这个、为什么现在做、为什么领域外也关心。
- **统计与诚信**：独立实验单位、重复、精确 n 与 P、Reporting Summary、图像诚信、数据/代码/材料声明。
- **可度量的去 AI 腔**：英文两级词表与十种句式，中文十一条规则与五类翻译腔的白名单，外加节奏度量与门禁命令。
- **防御性写作检查**：全文一段局限、摘要不留 caveat，每处限定过删除测试；修辞性减弱删掉，认识论校准保留。
- **按词性审中文表达**：六课法——先划谁做什么、每个修饰接回哪里，再试读字面与上下文两义，把疑点落到对应一课，最后给保留原意的最小改法。
- **病征清单**：动词弱化、“的”字链、介词框架、成分残缺与搭配，仍在同一参考文件里。
- **像 Nature 审稿人一样审**：十二类关注轴与实测频次、严重度模型、按论文指纹配审稿人、四段式报告（编辑信、带角色与置信度的审稿人、综合、任务表）。
- **用可核对的表回复**：二十一种策略、八种状态、修订任务表，把“稿子里真改了”和“只在信里写了”分开。
- **AI 写作与 AI 辅助图件**：披露、溯源、合成图像禁令、许可与负面清单。

### 修改与投稿

- **修改润色**：先修论证再修句子；去掉 AI 腔与翻译腔；中英对照标出改动。
- **保持作者文本**：轻度润色、基于作者语言的忠实扩写、翻译或修订模式；保留断言顺序与措辞，标出改动，源文件不动。
- **回复审稿**：逐条回复、意见跟踪表、动作映射、语气控制与修改清单。

## 它和普通写作提示词有什么不同

- **论证先于文字**：每个任务从主张、证据链与图级结论开始，句子在那之后。
- **断言台账**：每条断言标明状态：已确立、定义性、模型依赖、假说或前瞻实验。
- **分语域，不套一种腔**：同一句话在生物里谨慎、在数学里可能空洞；语域决定证据单位、动词上限与必须先定义的内容。
- **可度量的文风门**：检查器扫描模板对立、防御性表达、AI 词表、翻译腔与节奏；CI 会检查中英 README。
- **白名单改写**：中文规则只改命中列出触发的句子，保持信息与结构，拒绝去“修”本来不是标记的东西。
- **AI 负面清单**：文字、引文、数据与图像都有明确禁用项，终检查行为，不只看语气。
- **作者文本优先**：轻度润色保留断言顺序与措辞；修订模式在副本上操作，源文件不动。

## 背后的做法

顶刊稿子常见三类问题：论证单薄、证据放错位置、文字与图让忙碌的读者看不出重点。

流程按顺序跑六道门：组装、格式、文字、主张与统计、图件、投稿包。四道传统关口嵌在其中：动笔前查编辑契合，写作中管正文纪律，投稿前查报告诚信，返修时做逐点回复。

每道门都有具体产出：创新画布、断言表、图件合同、报告检查表、构建报告或回复跟踪表。每一步都让下一个决定可见。

## AI 使用底线

AI 可以辅助语言编辑、结构梳理、文献初筛、格式处理、写代码与调图件布局。署名作者必须是人，每条结论、引文、数字、图像与许可由作者负责。

未发表、机密、审稿中的材料与患者数据留在受控环境。数据、研究图像、参考文献、统计与批件都由作者核实。AI 推荐的文献逐条核对。

目标期刊要求披露时，写清工具、任务、涉及章节与核验过程。

完整政策表、2026 更新、AI 写作负面清单与审计见 references/ai-use-and-writing-integrity.md；记录模板见 assets/templates/ai-disclosure.md。政策会变，投稿前按目标期刊核对。

AI 辅助图件走独立政策。数据图用真实数据与代码；概念示意图、图形摘要与封面需要期刊许可、披露、人工核验与溯源记录。

图件政策与溯源见 references/ai-figures-and-visual-integrity.md；模板见 ai-image-provenance-record.md 与 ai-negative-checklist.md。

## 快速开始

1. 把一个或两个技能目录复制到 agent 的 skills 目录，references/ 与 assets/ 一起带上。
2. 刷新技能目录。
3. 直接说结果，例如“写完整论文”“按 Nature 模板排版”“去 AI 腔并跑门禁”。

~~~bash
python tools/install.py --target ~/.agents/skills --skills both --dry-run
python tools/install.py --target ~/.agents/skills --skills both
~~~

五个起手式：

- “用 natsci-writing-zh，把这些数据与图写成完整 Nature 论文，列出缺什么，并跑六道门。”
- “用 natsci-writing-zh，按数学论文写：先定义、再定理、再证明，不用评价性形容词。”
- “用 natsci-writing-zh，把 draft.md 装进 Nature 模板并通过格式检查。”
- “用 natsci-writing-zh，用白名单去 AI 腔，并把门禁报告给我。”
- “用 natsci-writing，投稿前核对每条引文与 AI 披露。”

## 包里有什么

- **SKILL.md**：操作手册，写清交付模式、标准、路由、语域与发布门槛（22 节）。
- **references/**：44 个英文、44 个中文参考文件，覆盖编辑契合、创新、正文纪律、统计、语言品味、AI 诚信、文献与引用、校对、Nature 章节写法、Perspective 生产、防御性写作、期刊模板与组装、结果章结构与标题语言、AI 腔、学科语域、写作剧本、图件技艺与项目图件规范。
- **assets/templates/**：24 个工作模板，覆盖论文提纲、图件合同、图注、回复信、数据声明、术语表、投稿信、创新画布、编辑审核、报告检查、图件证据地图、AI 披露、检索计划、交付清单、Perspective 提纲、编辑记录、概念图设计单、AI 图像溯源、AI 负面清单、去 AI 腔提示词包、词性表达审计表、审稿意见模板、修订任务表与研究故事审计表。
- **assets/journal-templates/**：Nature 与 Science 规格、生成的 .docx/.tex 模板、官方模板导入说明与来源登记。
- **assets/code/**：已测试的 Python 与 R 脚本，能画三联图并导出 SVG/PDF/600 dpi 图。
- **tools/**：校验器、带度量与门禁的文风检查器、安装器、manifest 生成器、期刊模板生成器、稿件组装器、格式检查器、模板导入器与 CI。
- **docs/**：架构、使用、迁移、发布与覆盖审计。

## 目录结构

~~~
NatSci-Writing-skills/
├── README.md / README.zh-CN.md
├── CHANGELOG.md / VERSION / LICENSE / NOTICE.md / AUTHORS.md / CITATION.cff
├── manifest.json
├── docs/            architecture, usage, migration, publishing, coverage audit
├── examples/        prompts 与可运行的期刊示例
├── tools/           validate, prose check, install, manifest, journal tools
├── .github/         CI validation workflow
└── skills/
    ├── natsci-writing/       SKILL.md, references/, assets/（templates、code、journal-templates）
    └── natsci-writing-zh/    同结构的中文版
~~~

每个技能自包含；复制时带上 references/ 与 assets/。

## 校验

~~~bash
python tools/validate_package.py --strict
python tools/check_prose_style.py README.md README.zh-CN.md --fail-on error
python tools/check_prose_style.py draft.md --gate
python tools/build_manuscript.py draft.md --journal nature --out build/draft.docx
python tools/check_journal_format.py build/draft.docx --journal nature
python tools/build_manifest.py --check
~~~

校验器检查 frontmatter、名称、版本、companion、参考链接、绝对路径、旧名称、资产与包文档，只用 Python 标准库。

文风检查器报告模板对立、防御性表达、AI 词表、翻译腔、节奏度量与门禁结论；期刊检查器报告页面、边距、行号、字体、行距、章节顺序与计数。

## 覆盖与边界

逐层对照作者标准、nature-skills 上游（提交 c6701db）、Nature/Science 要求、期刊 AI 政策与独立写作 skill，结果在 docs/COVERAGE-AUDIT.md。

期刊规格由公开要求编译并交叉核对，出版社会改；投稿前重新核对并更新规格，不要手改稿件去凑格式。

论文转专利、转 PPT、reader、实验日志、下载器这类外围模块单独安装，写作与图件主线保持集中。

## 版本、许可、来源与引用

当前版本：**1.5.2.0**（2026-12-12），版本记录见 CHANGELOG.md。

**许可**：源码可用，非商业的学术、科研与教学用途免费；可以复制、修改、再分发，需要署名。商业或盈利性用途需要单独书面许可，详见 LICENSE。

**作者与来源**：Chuanyang Liu；系统由作者自己的科研课题与长期与 AI 编程助手的对话建立。

**第三方**：改编袁一哲的 nature-skills（https://github.com/Yuan1z0825/nature-skills，Apache-2.0）、Adkid-Zephyr 的 anti-defensive-writing（https://github.com/Adkid-Zephyr/anti-defensive-writing-Skill，MIT）、linhucong814-cyber 的 lieflat-less-ai-tone（https://github.com/linhucong814-cyber/lieflat-less-ai-tone，MIT）；改编部分保留原条款，详见 NOTICE.md 与 LICENSES/。

## 引用

引用元数据在 CITATION.cff。

## 贡献

提交前跑严格校验与文风检查，更新 CHANGELOG.md 与 manifest.json，保持相对链接，只加入公开数据与已核实引文。
