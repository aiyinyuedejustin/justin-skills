# Glossary / sources / conflicts templates

## Glossary (inside Layer 0)

- 8–12 leading terms for a medium survey; expand if the domain is denser.
- One row: **词 | 一句话**. Optional deep link to the section that uses it.
- Define terms **before** the dense grid that depends on them.
- Prefer ordinary Chinese; keep unavoidable English tokens in backticks.

## sources.md

```markdown
# 来源

正文链接全部列于此，抓取于 YYYY-MM-DD。每条：`键 · 文档名：网址`。
正文显示用「厂商 + 文档名」；键只在 Markdown 链接定义里用。

## 前缀对照表
| 前缀 | 来源 |
|---|---|

## 全部来源
- `ex-doc` · Example Vendor Foo guide：<https://…>
```

Rules: one key → one URL; never retarget a key silently.

## conflicts.md

```markdown
# 冲突、未核实与已否定的说法

- **冲突**：两处官方不一，照录两边，不裁断。
- **未核实**：本轮没有官方原文。
- **已否定**：早先说法已被现行官方页或代码推翻。

| 类型 | 内容 | 来源 |
|---|---|---|
| 冲突 | … | [A][a]；[B][b] |
| 未核实 | … | [相关页][c] |
| 已否定 | … | [现行页][d] |
```

When evidence arrives, move a 未核实 row into the proper detail chapter and delete or rewrite the conflicts row — do not open a new "未知" book part.
