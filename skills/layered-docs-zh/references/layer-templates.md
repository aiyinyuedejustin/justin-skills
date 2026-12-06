# Layer templates

Copy and delete unused headings. Keep identifiers/paths in English when that is the industry default; explain in Chinese.

## README (repo map)

```markdown
# <主题>：<一句话给谁用>

<两句：读者是谁、读完能做什么。>

怎么读：第 0 层 [导读](docs/...) → 第 1 层 [对照/查表](docs/...) → 第 2 层 `docs/details/`（按需）。

| 层 | 文件 | 内容 |
|---|---|---|
| 0 | … | 开篇必懂、词表、全局地图、怎么选、往下读 |
| 1 | … | 查表用对照 |
| 2 | details/ | 按主题细节 |
| — | details/sources.md | 来源与前缀表 |
| — | details/conflicts.md | 冲突、未核实、已否定 |

官方说法打架或查无原文 → [冲突与未核实](docs/details/conflicts.md)。
```

## Layer 0 overview

```markdown
# <主题>：导读

> 这是第 0 层：只画全局地图。读完再按需查第 1 层；细节去 details/。
> 来源见 [来源](details/sources.md)；冲突见 [冲突与未核实](details/conflicts.md)。抓取日期：YYYY-MM-DD。

## 开篇先搞清的 N 件事
- **…**：一句；链到后文或 details。

## 先认识这些词
| 词 | 一句话 |
|---|---|

## 1. 全局地图
（分类怎么摆开、轴是什么）

## 2. 怎么选 / 常见分叉
## 3. 调用或使用时一定会遇到的几件事
（失败路径、边缘情况——织进正文）
## 往下读
| 你想… | 去 |
|---|---|
```

Budget: aim ~3000 汉字 for Layer 0 unless the user sets another number.

## Layer 1 lookup

Top note: **写代码/做选择时查；不要从头到尾读。**

Sections by "意思/决策" not by vendor dump. Link out to Layer 2 for worked detail.

## Layer 2 detail page

```markdown
# <主题切片>

> 查表回 [Layer1]；来源 / 冲突见 details 页眉统一入口。

## 行为要点
## 和易混对象的差别
## 失败与边缘
## 最小示例（可选）
```

One topic per file. Do not grow a second taxonomy inside a detail page — point back to the plan.
