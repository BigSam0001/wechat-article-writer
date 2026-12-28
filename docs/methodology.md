# 方法论依据：prompts.chat 互动书

本项目的方法论基准是开源项目 [f/prompts.chat](https://github.com/f/prompts.chat) 的《The Interactive Book of Prompting》（34 个 mdx 文件、31+ 章，含中文版）。

核心论点：**prompt 只是更大上下文的一部分**。系统提示、对话历史、RAG 检索、工具定义、用户偏好加在一起，才是上下文工程。

## 学习大纲（按原书章节）

### 前置
- `00a` 序 / `00b` 发展史 / `00c` 导言

### 模块一 · 基础与核心技法
- `01` Understanding AI Models：预测下一个 token，不「理解」也不记事
- `02` Anatomy of an Effective Prompt：任务、上下文、输入、约束、输出格式
- `03` Core Prompting Principles：具体、明确、给例子、拆任务
- `04` Role-Based Prompting：角色设定与专业化
- `06` Chain-of-Thought：让模型展示推理步骤
- `07` Few-Shot Learning：用输入输出对锁定格式与风格

### 模块二 · 结构化与工程化
- `08` Iterative Refinement：把一次性提问变成可复现流程
- `05` Structured Output：表格、列表、schema 约束
- `09` JSON / YAML Prompting：结构化数据抽取
- `10` System Prompts & Personas：全局行为边界
- `11` Prompt Chaining：多步串联，前一步输出喂给后一步
- `12` Handling Edge Cases：缺信息、拒答、歧义

### 模块三 · 上下文与质量保障
- `13` Multimodal Prompting：文本 + 图片 / 文件混合输入
- `14` Context Engineering：管理模型看到的一切
- `14a` Loop Engineering：先写 loop contract（goal / state / actions / observations / evaluator / success / failure / budget），再选框架；观测必须来自外部
- `15` Common Pitfalls / `16` Ethics & Responsible Use
- `17` Prompt Optimization：token 成本、一致性、可复现性

### 模块四 · 场景落地（按需查）
- `18` Writing Content / `19` Programming & Development
- `20` Education & Learning / `21` Business & Productivity
- `22` Creative Arts / `23` Research & Analysis / `24` Future of Prompting

### 模块五 · 从 Prompt 到 Team（新增主线）
- `24a` From Prompt to Team：五级阶梯 **Prompt → Skill → Agent → Bot → Team**，每级只加一样东西（可复用方法 / 工具与循环 / 时间与记忆 / 分工与交接）
- `25` Agents & Skills：`SKILL.md` 渐进式披露，目录包 = `SKILL.md` + `references/` + `templates/` + `examples/` + `scripts/`
- `26` The Harnesses：上下文装配、工具执行、权限、重试、限制、验证
- `27` Tools, MCP & Connectors
- `28` Persistent Bots：身份、记忆、定时任务、人工审批
- `28a` Software Development with AI：vibe coding vs. agentic engineering

## 与本项目的逐条对应

| 原书章节 | 本项目落地 | 文件 |
|---|---|---|
| 24a / 25 | 定级为 Skill 级；`description` 写触发与排除边界；目录包渐进式披露 | `SKILL.md` |
| 26 | 无发布权限，人工审批门；每次输出人工复核清单 | `SKILL.md`、`docs/workflow.md` |
| 14a | loop contract；外部观测来自校验器与人工复核，非模型自评 | `SKILL.md`、`docs/workflow.md` |
| 14 / 15 / 17 | `references/` 按需加载；防幻觉事实台账；确定性校验与版本化 | `references/`、`scripts/check_article.py` |
| 02 / 03 / 05 / 11 | 变量契约、五步 prompt chaining、结构化输出模板 | `SKILL.md`、`templates/article.md` |
| 12 | 必填缺失先提问、`[需补充]` 标记、超限升级人工 | `references/fact-rules.md` |

## 阅读建议

做工程落地不必从第 01 章顺啃，优先读 `02 → 03 → 05 → 09 → 10 → 14 → 14a → 24a → 25–28a`；写具体材料时再翻 `18–23` 章查模板。

英文目录：`github.com/f/prompts.chat/tree/main/src/content/book`；中文版在同级 `/zh`；提示词数据见仓库根目录 `PROMPTS.md` 与 `prompts.csv`。
