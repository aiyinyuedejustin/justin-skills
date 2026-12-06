# 背景与真实目的（给人看，不贴给 Cloud Agent）

> 本文件只放在 `justinatusa/research-skills` 私仓，供 Justin 自己对齐目标。  
> **不要**把全文粘贴进 Cloud Agent。Agent 只应执行同目录下的  
> [`harbor-unified-abstraction-research.md`](./harbor-unified-abstraction-research.md)。

---

## 真实情况

我在做**评测基建**。我们在官方 Harbor 版本之上，把 Harbor 相关能力打进自有镜像，并做了可插拔 adapter；Harbor 进程跑在我们这套镜像里，再去拉起题目 Pod 等。每次改基建往往要更新镜像。

现在策略/评测同学要接入大量 benchmark，这基本是个体力活。我想用 **10×～100×** 的方式帮他们：先把他们要接的几十个 benchmark 要来，从大处做分类学——看存在形式、展现形式、运行时状态，能抽象成几个组件、名词尽量贴近 Harbor 官方语义——然后我就能快速 get 到 30～40 个题的同与异，**反向推断**我们包在 Harbor 外的那一层够不够用，再迭代基建。

抽象与手册稳住之后，就可以给用户一份**接入手册**：常见形态的百分之七八十都调研并适配过思路了，我这边省事。最终还可能沉淀成 skills（例如需要 judge 模型时，除了被测模型 API/secret，还要传入 judge；有的要 GPU；有的要出网/MCP 等）。这些有的我已知，肯定还不够，所以要靠调研补全。

## 对 Agent 怎么说（刻意脱敏）

对 Cloud Agent **只**说：

- 使用官方 Harbor **0.23.0**（钉死）
- 用户会提供待接入 benchmark list
- 产出：分层调研报告、组件抽象、转化/接入手册雏形、registry、每题介绍卡、本地 `notes/sources/<id>/`、葫芦轮回 + 对抗审查
- **不要**写我们内部镜像/adapter/公司流程等真心话

## 两份文档怎么用

| 文件 | 给谁 | 用途 |
|---|---|---|
| 本文件 `…-BACKGROUND.md` | Justin | 对齐真实目的；改目标时先改这里，再同步改提示词里的对外表述 |
| `harbor-unified-abstraction-research.md` | Cloud Agent | 发新 session 后整份执行；跑上就不管 |

## 发车清单（prepare）

1. Environment 已 Save（harbor==0.23.0 + Docker 等）
2. 把 `harbor-unified-abstraction-research.md` 拷进 Origin 仓 `justin-2/benchmarkresearchanddesign`（例如 `prompts/`）
3. 新开 Cloud Agent / Project：选该 Origin 仓 + 已存环境
4. 首条消息：执行仓内该 md（或粘贴全文）；list 稍后可追加
5. Justin 可离开；结果以仓内 `docs/` 与 final-report 为准
