# 示例任务：近年流行的 LLM / Agent Benchmark 与 Harbor 适配调研

> 本文件是 `TEMPLATE.md` 的**一份填好的例子**。  
> Benchmark / Harbor 只应出现在本文件，不要写进 `skills/`。

先遵循：

- `skills/taxonomy-deep-research/SKILL.md`（及 references）
- `skills/layered-docs-zh/SKILL.md`（及 references）
- `skills/research-preferences/SKILL.md`

## 元信息

| 项 | 值 |
|---|---|
| 读者 | 要选型 agent 评测、并考虑接到 Harbor 上的工程师 |
| 最终形态 | 中文分层手册 + item registry（docs/ 可公开审阅；notes/ 留过程） |
| 成稿语言 | 读者文档中文；notes 英文可 |
| 时区 | Asia/Shanghai |
| 输出 | 新建工作目录或用户指定仓；**不要**改 `justinatusa/llm-api-protocols` 等冻结仓 |
| Harbor 是什么 | Laude / Terminal-Bench 一系的 agent 评测框架；官方仓见 https://github.com/laude-institute/harbor （亦见 https://github.com/harbor-framework/harbor ）· 文档 https://harborframework.com/docs |

## Harbor 版本（需核实）

- 用户口头印象：**「V22」** → 记为 **`[to confirm]`**（可能指 `v0.22.x`）
- 本提示起草时 `gh` 所见 latest release tag：**`v0.23.0`**（发布日约 2026-09-12 UTC → 换算 Asia/Shanghai 为 2026-09-12 中午前后）
- 要求：以官方仓 release/tag **当场再查一次**为准，在 `sources.md` 与 Layer0 写明核实日与 tag；若与「V22」不一致，在 `conflicts.md` 登一条「用户口头 vs 仓标签」，不要擅自裁断用户意图

## Done-when

- [ ] Registry：以近约一年 frontier 模型 **官方 model card / system card 点名**的 agent/LLM 评测为主，目标详表约 **70–80**；registry 可扩到 **100–200**；明确**降权**已饱和旧集（如经典 MMLU 整页当主角）
- [ ] 纳入规则写清（何谓「最近流行」、何谓「官方卡曾报告」）；排除规则写清
- [ ] 维度经 ~10 个多样本试跑后冻结或记录重写
- [ ] Layer0（开篇必懂 + 词表 + 地图 + 怎么选 + 往下读）+ Layer1 查表 + 必要 Layer2 + `sources.md` + `conflicts.md`
- [ ] 验证：抽样约 20 条链接；通读声明须带行数+末段关键词+SHA
- [ ] 最终报告：变更文件、未核实项、小下一步；冻结后不打结构

## 调研范围

- **纳入：** 近约一年发布的 frontier 模型官方卡/系统卡中出现的、仍被社区用来比 agent/LLM 能力的 benchmark；以及与 Terminal-Bench / Harbor 生态直接相关的任务集
- **排除/降权：** 早已饱和、官方卡几乎只作遗留对比的旧题（例：把 MMLU 当主对象）；纯产品营销榜；无公开任务说明的私有集（可登记为未核实，不编造）
- **证据：** 官方卡、benchmark 官方文档/论文页、官方任务仓源码；抓取日写入 sources

## 用户给定维度（必须覆盖）

1. **任务/基准形态 taxonomy**（共通点与差异：静态题、交互环境、多步工具、终端、浏览、代码修复…）
2. **接入 / 集成方式**（API、容器任务包、排行榜提交、本地 harness…）
3. **接到 Harbor 要改什么**（对照 Harbor 当前核实版本的任务/环境模型；标出未知）
4. **需要提前准备什么**（数据集、密钥、镜像、oracle、评分脚本…）
5. **任务容器是否需要出网**（外呼 MCP / Web API / 模型端点等）
6. **评分器：** 确定性 grader vs 需要 **LLM judge**（独立模型）
7. **任务容器形态：** 单容器 vs 多容器
8. **Agent vs agent loop；agent runtime 跑在哪**（Harbor 进程内 vs 与任务同 Pod 等——以官方文档/源码为准，未知则 `unknown`）
9. **是否依赖 K8s**；多容器 Pod 相关约束
10. **GPU / 加速器需求**

请补充其他常见重要维度，在 taxonomy 计划中标 **`[addition]`**（例如：可复现随机种子、费用、人类基线、污染/泄漏风险、许可证、是否允许互联网工具、评分 flakiness 等）——只加能服务读者决策的轴。

## 工作方式

1. 首 commit：大纲 + taxonomy 计划 + registry 表头 + Done-when
2. 先试 10 个多样本（不同形态：终端、软件工程、浏览、工具调用、长上下文…）
3. 分波次：先「官方卡高频」再长尾；每波 push
4. 子代理 → `notes/` only；协调者 → `docs/` + 权威 registry
5. 冲突照录；单元格可 `unknown`；禁止猜 Harbor 内部行为
6. 不要安装技能到宿主库；不要套娃 Cloud Agent；不要碰冻结仓

## 交付提醒

Layer0 用白话讲清：什么是 Harbor、它和 Terminal-Bench 的关系、本手册怎么帮读者决定「该不该迁 / 迁的成本在哪」。细节进查表与 details；不要写成论文。
