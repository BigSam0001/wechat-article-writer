# 微信公众号文章写作流程

本文件记录「从需求到成片」的完整流程，供团队复用与评审。

## 阶梯定位

按 prompts.chat 互动书 24a 章，本项目当前是 **Skill 级**：保存的方法，按需加载，无发布权限。不越级做自动采集与自动发布。

## 五步流程（prompt chaining）

| 步骤 | 输入 | 动作 | 输出 | 门控 |
|---|---|---|---|---|
| 1 选题与大纲 | `${topic}` `${audience}` `${material}` | 生成 3 个标题备选 + 结构大纲 | 大纲 | **人工确认**后才写正文 |
| 2 事实台账 | `${material}` | 每条事实绑定素材出处；无出处标 `[需补充]` | `fact-ledger.md` | 缺失则退回补料 |
| 3 成稿 | 已确认大纲 + 台账 + `references/brand-voice.md` | 按 `templates/article.md` 写作 | `article.md` | — |
| 4 确定性校验 | `article.md` | `python scripts/check_article.py ... --json` | `check-report.json` | `HIGH = 0` 才放行 |
| 5 人工复核与归档 | 成稿 + 报告 + 台账 | 核对事实、语气、合规，归档到 `outputs/` | 可交付成片 | **人工复核**，不代发 |

## Loop contract（14a 章）

- **goal**：事实 100% 可溯源、格式与语气合规的公众号成稿
- **state**：已确认大纲 + 事实台账 + 校验报告（不存模型私有推理）
- **actions**：读取素材、生成大纲 / 正文、运行 checker；不含发布 / 外发
- **observations**：checker 报告 + 人工复核意见（外部信号，不是模型自评）
- **evaluator**：确定性脚本判格式，独立 reviewer 判事实与语气（maker / checker 分离）
- **success**：`HIGH = 0`、事实全部溯源、人工确认
- **failure**：素材冲突或不足 → 退回复料，不靠猜补齐
- **budget**：最多 2 轮修订，超限升级人工

## 渐进式披露（25 章）

`SKILL.md` 的 `description` 只在命中「写公众号文章 / 推文 / 选题成文」时加载全文；`references/brand-voice.md` 与 `fact-rules.md` 在成稿阶段才装入上下文。不把全部规范一次性塞满上下文（14 章）。

## 验收口径

给定 5 个真实选题与素材：3 个以上一次通过确定性校验（`HIGH = 0`），事实错误 0 条，人工改稿 ≤ 15 分钟 / 篇。

## 版本路线

v0.1 单条提示词 → **v0.2 目录包 + 校验器 + 成片归档（当前）** → v0.3 评测集 + CI 门禁 → v0.4 接入 harness / MCP + 人工审批门。
