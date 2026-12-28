# 事实台账

选题：`别再堆 Prompt 了：2026 年底，Agent Skills 正在变成团队的「可执行 SOP」`
受众：公众号泛技术读者
素材集 `${material}`：M1–M5（用户于 2026-12-28 确认全部采纳）

## 外部事实（仅来自 M1–M5）

| 事实陈述 | 素材出处 | 类型 | 核验提醒 |
|---|---|---|---|
| 2026 年 12 月 7 日，OpenAI、英伟达、微软、Notion 等共同推动 Interoperable Context 互操作倡议 | M1 [Interoperable Context 倡议解读](https://adg.csdn.net/6b18b96ee5f4ca4eff96eccb.html) | 事件 | 属推动标准化的合作倡议，非「已实现互通」；发布前核验官方公告 |
| 倡议重点提到 Agent Skills、MCP、AGENTS.md、Agent Plugins 四项已有技术或标准 | M1 | 事件 | 同上 |
| Agent Skills 以目录包形式承载可复用流程，通常包含 `SKILL.md` 及脚本、参考资料 | M1 | 定义 | 与 M3、M4 一致 |
| A2A 是相关协作协议，未被列入该倡议明确提到的四项标准 | M1 | 定义 | 正文不混同 |
| 12 月 17 至 18 日编码 Agent 与开发工具链集中更新 | M2 [编码 Agent 工具链周报](https://devpress.csdn.net/aibjcy/6b25e93e40858c2d88231854.html) | 事件 | 第三方周报口径 |
| 该周报记载 Claude Code v2.1.353 让 MCP Skills 正式可用，技能包可挂到 MCP 通道供本地编码 Agent 调用 | M2 | 事件 | 版本号与可用性发布前核验官方更新日志 |
| Skills 与 MCP 合流降低工具网关与技能分发门槛，但技能包质量与安全性进入 Agent 执行链 | M2 | 结论 | 观点性判断，标注来源 |
| 渐进式披露分三层：L1 元数据常驻、L2 命中后加载 `SKILL.md`、L3 按需读取参考文档或执行脚本 | M3 [渐进式披露上下文工程](https://blog.csdn.net/Kingairy/article/details/168561073)、M4 [Anthropic Agent Skills 实战](https://cloud.baidu.com/article/9726606) | 方法论 | 社区解读，正文以机制描述为主，不引未经核验的数字 |
| `description` 是 Agent 决定是否启用技能的主要（M3 称唯一）依据 | M3、M4 | 方法论 | 两篇表述略有强弱差异，正文取「主要依据」 |
| 必须每次遵守的约束写进 `SKILL.md` 正文，长材料放 `references/`，确定性计算写成脚本 | M4 | 方法论 | 社区文章，注明以官方文档为准 |
| 技能包含 `scripts/` 时可被执行，第三方技能需先审查来源与权限 | M2、M4 | 风险结论 | 与 M4 的安装安全建议一致 |
| 业界讨论将工程重点概括为 Prompt Engineering → Context Engineering → Harness Engineering 的演进 | M5 [大模型越来越强，我们还需要 Agent 吗](https://devpress.csdn.net/aibjcy/6b23aa5d40858c2d8822bf54.html) | 观点 | 引述为「一种常见归纳」，不作事实断言 |
| 厂商正吸收部分上下文压缩、任务调度与托管执行能力；自建价值仍在业务场景、领域知识、权限审计、成本管理与确定性流程 | M5 | 观点 | 引述观点 |

## 本项目自有事实（非外部素材，作为示例资产引用）

| 事实陈述 | 出处 |
|---|---|
| 本项目 `wechat-article-writer` 是 Skill 级目录包，含 `SKILL.md`、`references/`、`templates/`、`examples/`、`evals/`、`scripts/check_article.py` | 本仓库根目录与 `SKILL.md` |
| 流程设两个人工门：大纲确认、成稿人工复核；本 skill 无发布权限 | `docs/workflow.md` |
| 校验器为零依赖 Python 脚本，输出 HIGH / WARN / INFO 分级，支持 `--json` 与 `--fail-on warn` | `scripts/check_article.py` |
| 成片归档到 `outputs/YYYY-MM-DD-<短名>/`，含 `article.md`、`fact-ledger.md`、`check-report.json` | `outputs/README.md` |

## 核验责任

脚本只能检查格式与占位符。上文标注「核验提醒」的日期、版本号与数字，发布前由人工对照官方来源复核；事实真实性不由生成者自证。
