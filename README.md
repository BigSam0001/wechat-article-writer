# wechat-article-writer

![散落提示词组织为模块化技能包](outputs/2026-12-28-agent-skills-sop/images/agent-skills-cover.png)

**先看：[START_HERE.md](START_HERE.md)（实例 + 操作手册直达入口）**

基于 [prompts.chat](https://github.com/f/prompts.chat) 互动书方法论构建的微信公众号文章写作 Skill 包。

不是「一条提示词」，而是一个可复用、可校验、可评测的工程资产目录：触发契约 + 品牌规范 + 输出模板 + 示例 + 确定性校验脚本 + 评测集 + CI。

## 设计依据

| 方法论来源 | 在本项目的落地 |
|---|---|
| 24a From Prompt to Team | `SKILL.md` 的 `description` 是渐进式触发契约，写明何时用、何时不用 |
| 25 Agents & Skills | 目录包结构：`SKILL.md` + `references/` + `templates/` + `examples/` + `scripts/` |
| 26 The Harnesses | 本 skill 无发布权限；高风险动作交人工审批 |
| 14a Loop Engineering | `SKILL.md` 内的 loop contract：goal / state / observations / evaluator / budget / exit |
| 14 / 15 / 17 | 按需加载上下文、防幻觉规则、可评测与迭代 |

## 目录结构

```text
wechat-article-writer/
  SKILL.md                     # 触发契约、变量、流程、硬约束、退出条件
  references/brand-voice.md    # 语气、排版、禁用词
  references/fact-rules.md     # 事实溯源与引用规则
  templates/article.md         # 成稿输出模板
  examples/cases.md            # 正例 + 边界例（素材不足）
  scripts/check_article.py     # 确定性校验器（标准库，零依赖）
  evals/cases.jsonl            # 评测集
  docs/                        # 方法论、方案骨架、提问规范、复现指南、流程
  outputs/                     # 成片归档（每篇独立目录）
  .github/workflows/ci.yml     # GitHub Actions 自动校验（可选，未上线）
```

## 文档导航

| 文档 | 用途 |
|---|---|
| `docs/methodology.md` | prompts.chat 互动书大纲与本项目逐条映射 |
| `docs/proposal-outline.md` | Prompts 工程体系建设方案骨架与验收口径写法 |
| `docs/task-prompting-guide.md` | 给 AI 下工程任务的提问规范与对照模板 |
| `docs/workflow.md` | 五步写作流程、loop contract、渐进式披露 |
| `docs/reproduce.md` | 给同事的 15 分钟复现指南 |
| `outputs/README.md` | 成片归档规范与脱敏要求 |

**内部材料隔离**：涉及内部需求原文、截图、预算与未公开项目名的资料放本地 `internal/`（已加入 `.gitignore`），不进入公开仓库。

## 快速开始

```bash
# 1. 校验示例成稿
python scripts/check_article.py examples/sample-article.md

# 2. 输出 JSON 供程序消费
python scripts/check_article.py examples/sample-article.md --json

# 3. CI 门禁模式：出现 WARN 也返回非零
python scripts/check_article.py examples/sample-article.md --fail-on warn
```

退出码：`0` 通过；`1` 发现问题；`2` 用法错误。

## 验收口径（Definition of Done）

给定 5 个真实选题与素材：

- 3 个以上一次通过确定性校验（`HIGH = 0`）
- 事实错误 0 条，每条事实可追溯到输入素材
- 人工改稿耗时 ≤ 15 分钟 / 篇

## 变量契约

| 变量 | 必填 | 默认值 | 说明 |
|---|---|---|---|
| `${topic}` | 是 | — | 选题 |
| `${material}` | 是 | — | 事实素材（链接 / 笔记 / 数据） |
| `${audience}` | 是 | — | 目标读者 |
| `${tone}` | 否 | 专业克制 | 语气 |
| `${word_count}` | 否 | 1500 | 目标字数 |

## 版本路线

- **v0.1** 单条提示词验证内容质量
- **v0.2** 目录包 + 确定性校验器（当前）
- **v0.3** 评测集 + CI 门禁
- **v0.4** 接入 harness / MCP + 人工审批门
- 之后才考虑升级为 Agent / Bot（自动采集素材、排期、配图、发布）

## License

MIT
