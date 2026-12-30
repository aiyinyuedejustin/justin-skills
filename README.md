# Justin Skills

主账号公开技能仓库，默认分支 `main`。保留原技能名称、完整参考资料、资产和各自许可证。提交前请检查内容能否公开。取回基线日期：**2026-12-06**。

## Colab on Demand

[操作流程](skills/use-colab/SKILL.md) · [接入 Google 官方 MCP 与只读验收](plugins/colab-on-demand/README.md) · [构建脚本](plugins/colab-on-demand/build.py)

这是本仓新增的原创流程，独立于下方的上游迁移台账。个人插件按需读取 `main` 上的流程。未授权计算时只做查询，指定仅用 MCP 时禁止回退到网页。账号映射、OAuth 凭据和运行记录留在私有环境中。发布包和 Google 授权单独管理。

## 技能与上游基线

| 技能 | 来源仓库 | 精确上游路径 | 基线提交 | 状态 |
|---|---|---|---|---|
| [layered-docs-zh](skills/layered-docs-zh/SKILL.md) | [justinatusa/research-skills](https://github.com/justinatusa/research-skills) | `skills/layered-docs-zh` | `d8cd588133aabcbf9f6efdc99e89b982289eb9b2` | unmodified |
| [research-preferences](skills/research-preferences/SKILL.md) | [justinatusa/research-skills](https://github.com/justinatusa/research-skills) | `skills/research-preferences` | `d8cd588133aabcbf9f6efdc99e89b982289eb9b2` | unmodified |
| [taxonomy-deep-research](skills/taxonomy-deep-research/SKILL.md) | [justinatusa/research-skills](https://github.com/justinatusa/research-skills) | `skills/taxonomy-deep-research` | `d8cd588133aabcbf9f6efdc99e89b982289eb9b2` | unmodified |
| [university-coursebook](skills/university-coursebook/SKILL.md) | [justinatusa/university-skill](https://github.com/justinatusa/university-skill) | `skills/university-coursebook` | `783073d478f11c1c05b8ddfaa4db9bb0670c89a1` | unmodified |
| [university-textbook](skills/university-textbook/SKILL.md) | [justinatusa/university-skill](https://github.com/justinatusa/university-skill) | `skills/university-textbook` | `783073d478f11c1c05b8ddfaa4db9bb0670c89a1` | unmodified |
| [bench-explainer](skills/bench-explainer/SKILL.md) | [justinatusa/llm-eval-scoring-taxonomy](https://github.com/justinatusa/llm-eval-scoring-taxonomy) | `.agent/skills/bench-explainer` | `d0cb1edb70b592c38f613542ab20316d273f0b2f` | unmodified |
| [bench-explainer-v2](skills/bench-explainer-v2/SKILL.md) | [justinatusa/llm-eval-scoring-taxonomy](https://github.com/justinatusa/llm-eval-scoring-taxonomy) | `.agent/skills/bench-explainer-v2` | `d0cb1edb70b592c38f613542ab20316d273f0b2f` | adapted（外部资源与权限发现） |
| [socratic-tutor](skills/socratic-tutor/SKILL.md) | [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | `socratic-tutor` | `45a7e47ad18b692e0df94df5619bc38b482f3d51` | unmodified |
| [explorable-explanations](skills/explorable-explanations/SKILL.md) | [nityeshaga/claude-home-base](https://github.com/nityeshaga/claude-home-base) | `plugins/creative/skills/explorable-explanations` | `a74d21dbde53364c8105834ca70213f6330d2c96` | adapted |
| [crash-course](skills/crash-course/SKILL.md) | [oleg-koval/agent-skills](https://github.com/oleg-koval/agent-skills) | `plugins/olko-reflection/skills/crash-course` | `f711e00ca3e6e3231baa76f19976334c6b70a96d` | adapted |
| [expert-lens](skills/expert-lens/SKILL.md) | [d-wwei/learn-anything](https://github.com/d-wwei/learn-anything) | `SKILL.md` | `278ca5722c7473fcf9743d333c0229054c93f4fc` | inspired-original（用户确认 V2） |
| [extract-wisdom](skills/extract-wisdom/SKILL.md) | [danielmiessler/Fabric](https://github.com/danielmiessler/Fabric) | `data/patterns/extract_wisdom/system.md` | `4004c51b9e54356ce64015b6d649ac4765cbde08` | inspired-original（用户确认 V2） |
| project-architecture-map | [justinatusa/justin-skills](https://github.com/justinatusa/justin-skills) | `skills/project-architecture-map` | `d46c632676e5383c4684367a55540dc73832030d` | blocked-not-copied |

完整、可供 AI 读取的台账见 [sources.json](provenance/sources.json)：包含来源 URL、精确路径与 commit、取回日期、许可证、原始可见性、原样/适配状态及简要改动。[逐文件清单](provenance/file-inventory.json)记录复制前的 Git blob ID 与路径；这是迁移审计记录，不是插件运行时校验层。[许可证范围](LICENSES.md)适用于本集合，禁止统一套用 MIT。

## 六个月后怎样检查更新

将本段和 sources.json 交给 AI：

1. 只读检查每个来源当前默认分支，记录新的完整 commit；先检查许可证和引用文件是否改变。
2. 对每项 compare_paths 比较 baseline_commit 与新 commit。检查新增、删除的 references、assets、LICENSE 和路径移动；不要只看 SKILL.md。不要把辅助来源的“许可证核验提交”误作 Nityesh 实际采用它们的历史提交。
3. 原样技能给出差异摘要；适配技能用“旧上游 → 新上游”和“旧上游 → 本仓当前版本”作三方比较。两份适配入口的完整旧上游副本在 provenance/baselines/，所有参考文件仍为基线原样。
4. 列出值得更新的教学变化、许可证变化、对 ChatGPT 适配的影响；由用户决定是否更新实际使用版本。**禁止自动覆盖、自动同步或绕过许可阻塞。** 更新时保留本地适配，再同步修改台账和文件清单。

不创建定时任务；需要时由用户启动只读对比。

## ChatGPT 插件

| 插件 | 版本 | 可见性 |
|---|---|---|
| [Bench Explainer](https://chatgpt.com/plugins/plugins_6b13f131fc7481919b4e76e9d81e0703) | 0.1.2 | 私有 |
| [Socratic Tutor](https://chatgpt.com/plugins/plugins_6b14e459f2288191a326bf24516276d6) | 0.1.0 | 私有 |
| [Explorable Explanations](https://chatgpt.com/plugins/plugins_6b14e463c7a88191a31373b176745b62) | 0.1.0 | 私有 |
| [Crash Course](https://chatgpt.com/plugins/plugins_6b14e46ed53c8191b342f96563599501) | 0.1.0 | 私有 |
| [Expert Lens](https://chatgpt.com/plugins/plugins_6b150a48b43c819181b1304dd88483f3) | 0.1.0 | 私有 |
| [Extract Wisdom](https://chatgpt.com/plugins/plugins_6b150a530dd48191b3a37761fa86fffc) | 0.1.0 | 私有 |

保存后的配置已回读；根据保存配置中的直接路径，通过主账号 GitHub 连接器实际读取成功。尚未在新聊天跑完整教学流程。详细证据与旧仓处置见 [validation.json](provenance/validation.json)。

Bench Explainer 保持现有插件身份，仅动态加载 `skills/bench-explainer-v2/SKILL.md`。V1 `bench-explainer` 只作为完整保留版本。

Socratic Tutor、Explorable Explanations、Crash Course 各用独立私有薄封装，直接通过已连接 GitHub 主账号读取本仓 main 下对应技能。封装中不复制教学主体，不加 SHA256、中间索引加载器或新服务器。Explorable 也从同一技能路径读取所需 references。读取失败必须说明具体文件，不冒称已按技能运行。

Expert Lens 与 Extract Wisdom 是受上述上游设计启发的独立轻量中文版 V2，不是上游逐字复制；均仅含一个 SKILL.md。两个私有插件直接按需读取对应的 main 路径，已回读核对封装与 GitHub 正文；尚未在新聊天执行完整教学。上游更新时先比较并评估可借鉴的设计变化，不直接以原版覆盖本地正文。

不创建 university 插件。University 原仓与 llm-eval-scoring-taxonomy 原仓均保持不动。

## 迁移范围和保留项

- research-skills：三个技能、全部 references、完整 prompts/ 以及原 README 已迁移，私有性质保留。没有证据足以证明所有外部安装和调用都已切换，因此不归档原仓。
- university-skill：两个技能及所有配套 references、LaTeX 模板、原仓 assets/（含示例 PDF）均已复制；原 README 存档在 provenance/original-readmes/，其中旧相对链接应以原仓链接理解，不作为新仓入口。
- llm-eval-scoring-taxonomy：只复制两个技能，不复制整本书或改动原仓；两份技能原名、正文均保留。
- 旧 justin-skills：唯一的 project-architecture-map 标注第三方 Gist 原文，原文及示意图片未发现再分发授权，因此不复制。来源、精确旧仓 commit 和阻塞已进入台账；旧仓继续保留相关内容，不能声称全部迁移完成。

安装一个技能时请复制其整个目录，包括 references、assets 和许可证；University 的完整示例 PDF 位于仓库根 assets/samples/pdfs/。

旧 justinatusa/justin-skills 已标为停用维护入口并指向本仓；research-skills 已加维护迁移说明。两者内容和可见性保留，均未归档或删除。
