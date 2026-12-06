# research-skills

给 Justin 审阅的**通用**调研 / 分层文档技能包：taxonomy + 多来源深挖 + 中文分层成稿。  
**尚未**装进本机 skill 库；请先审再决定是否安装。

本仓不含某个主题的事实百科。主题范围只写在 `prompts/` 的任务提示里。

## 三个技能

| 技能 | 做什么 | 何时触发（中/英） |
|---|---|---|
| [taxonomy-deep-research](skills/taxonomy-deep-research/) | 先定维度与 item registry，再按官方文档+官方源码收集证据、分类；新条目能打穿轴时重写 taxonomy | taxonomy / 分类体系 / 对照表 / 证据驱动 / deep research across vendors |
| [layered-docs-zh](skills/layered-docs-zh/) | 把调研收成中文分层手册：Layer0 导读+词表 → Layer1 查表 → Layer2 细节 + sources/conflicts | 分层文档 / 导读 / 词表先行 / 白话中文手册 / 往下读 |
| [research-preferences](skills/research-preferences/) | Justin 调研成稿的耐久偏好：中文读者文、docs/notes 分离、合并需批准、通读证明、反提前收工 | Justin 偏好 / 中文成稿 / 合并前审批 / proof-of-reading / anti-early-stop |

每个 `SKILL.md` 保持短；细节在同目录 `references/`（progressive disclosure）。

## 怎么用

### Cursor

官方约定（见 [Cursor Agent Skills](https://cursor.com/docs/skills.md)）：把技能文件夹放到项目或用户目录后即可被发现：

- 项目：`.cursor/skills/<name>/SKILL.md` 或 `.agents/skills/<name>/SKILL.md`
- 用户：`~/.cursor/skills/<name>/SKILL.md` 或 `~/.agents/skills/<name>/SKILL.md`
- 兼容：Cursor 也会加载 `.claude/skills/`、`~/.claude/skills/`

聊天里可用 `/技能名` 手动调用；描述写清楚时模型也可能自动选用。

Cloud Agent：用户级 `~/.cursor/skills/` 需在 Settings → Agents 打开 **Sync Skills for Cloud Agents** 才会同步；更稳的做法是把本仓技能放进**目标仓库的** `.cursor/skills/` 再开 Cloud Agent，或把任务提示（`prompts/`）整段贴进 Cloud Agent 说明，并写明技能路径。

### Claude Code

官方约定（见 [Claude Code Skills](https://code.claude.com/docs/en/skills.md)）：

- 项目：`.claude/skills/<name>/SKILL.md`
- 用户：`~/.claude/skills/<name>/SKILL.md`

同样可用 `/技能名`；技能目录变更一般会在当前会话被拾取。

### 只贴提示、不安装

复制 [prompts/TEMPLATE.md](prompts/TEMPLATE.md)，填占位符，在提示里写明本仓三个技能的路径（或把 `SKILL.md` 正文贴进提示）。示例任务见 [prompts/example-agent-benchmarks-harbor.md](prompts/example-agent-benchmarks-harbor.md)（**唯一**出现具体 benchmark / Harbor 主题的地方）。

## 刻意不做

- 不把 LLM API 协议、某次 handbook 正文写进技能
- 不在技能里固化单一领域例句；需要举例时在 reference 里轮换多领域
- 不调用 `update_state`、不写入 `/home/box/agent-data/workflows`
- 不碰冻结仓（任务书另有声明时以任务书为准）

## 写作规范来源（真实 URL）

本仓技能写法对照了：

1. 本机约定：`/home/box/agent-data/managed-skills/skills/skill-authoring/SKILL.md`（Cursor/Grok 本地 skill 格式：`name` +「何时用」型 `description`）
2. Matt Pocock — `writing-for-agents`（原 `writing-great-skills`）：  
   https://github.com/mattpocock/skills/tree/main/skills/productivity/writing-for-agents  
   https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md  
   https://github.com/mattpocock/skills/blob/main/docs/productivity/writing-for-agents.md
3. Anthropic — Agent Skills 与 skill-creator：  
   https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills  
   https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md  
   https://github.com/anthropics/skills
4. 安装路径核对：  
   https://cursor.com/docs/skills.md  
   https://code.claude.com/docs/en/skills.md

吸收的要点：description 写成触发条件；`SKILL.md` 短、细节进 reference；祈使句；可检查的完成条件；少解释模型已知常识；避免把一次任务过拟合进技能。

## 目录

```
skills/taxonomy-deep-research/   # 调研与分类
skills/layered-docs-zh/          # 中文分层成稿
skills/research-preferences/     # 耐久偏好
prompts/                         # 可粘贴任务提示（含一个范例）
```
