# 标题备选

1. 别再堆 Prompt 了：2026 年底，Agent Skills 正在变成团队的「可执行 SOP」
2. 从一段提示词到一个技能包：AI 工作流怎么变成可复用的团队资产
3. Skills 与 MCP 合流之后，普通技术团队该把力气花在哪一层

## 摘要

2026 年底，Agent Skills 从尝鲜技巧变成团队资产的打包格式。本文讲清渐进式披露、Skill 与 MCP 的分工，以及一个能验收的最小样板，帮你判断哪些工程值得自己做。

## 正文

![封面：散落提示词组织为模块化技能包](images/agent-skills-cover.png)

### 一、从「攒提示词」到「打包方法」

前两年，提示词工程的重心是怎么把话说得更巧：设定角色、给示例、拆步骤。

一种常见归纳是，重点后来转向了上下文工程，再转向围绕工具、状态与验证的运行环境工程（据 [大模型越来越强，我们还需要 Agent 吗](https://devpress.csdn.net/aibjcy/6b23aa5d40858c2d8822bf54.html) 的梳理，这属于业界观点，不是行业标准定义）。

变化不在于写句子本身失效了。而在于单次提示词难以承载团队规范、参考资料和校验动作，也难以版本化。

于是「把一套做事方法打包」开始取代「把一句咒语写漂亮」。Agent Skills 正是这个思路下的产物。

### 二、年底这两件事，把方向钉死了

据 [Interoperable Context 倡议解读](https://adg.csdn.net/6b18b96ee5f4ca4eff96eccb.html)，2026 年 12 月 7 日，OpenAI、英伟达、微软、Notion 等共同推动一项互操作倡议，希望让不同 Agent 更方便地共享技能与上下文。

倡议重点提到四项已有技术或标准：Agent Skills、MCP、AGENTS.md 与 Agent Plugins。注意，这是推动标准化的合作倡议，不等于所有 Agent 已经互通。

另一边，据 [编码 Agent 与开发工具链周报](https://devpress.csdn.net/aibjcy/6b25e93e40858c2d88231854.html) 记载，12 月 17 至 18 日工具链集中更新，其中 Claude Code v2.1.353 让 MCP Skills 正式可用。

简单说，技能包可以挂到 MCP 通道上供本地编码 Agent 调用。版本号与开放范围请以官方更新日志为准。

两件事指向同一趋势：技能分发的门槛在下降，一个技能包挂到多个 Agent 上正在成为通例。

![2026 年 12 月技能分发时间线](images/timeline.svg)

### 三、Skill 值钱的地方，不是它更长

很多人把 Skill 理解成「更长的系统提示词」。这恰恰搞反了。

据 [渐进式披露上下文工程](https://blog.csdn.net/Kingairy/article/details/168561073) 与 [Anthropic Agent Skills 实战](https://cloud.baidu.com/article/9726606) 的介绍，Agent Skills 采用三层加载：

第一层是元数据，技能名与 description 常驻上下文，让 Agent 知道自己有哪些能力。第二层是命中任务后才读取的 `SKILL.md` 正文。第三层是执行时才打开的参考文档与脚本。

这套机制叫渐进式披露。广度几乎免费，深度用时才付费。

由此带出三条写 Skill 的硬规则。`description` 是触发的主要依据，写「处理文档」这类泛化描述等于没写。

必须每次遵守的约束写进 `SKILL.md` 正文，长材料拆到 `references/`，确定性计算交给脚本而不是让模型心算。

还要分清 Skill 与 MCP：Skill 装的是流程与规范，告诉 Agent 怎么做事；MCP 解决的是连接外部工具与数据，让 Agent 能动手。

![渐进式披露三层加载模型](images/progressive-disclosure.svg)

### 四、一个能验收的最小样板

光讲概念没用。看一个已经跑通的例子：`wechat-article-writer`，一个微信公众号文章写作技能包（本仓库自有资产）。

它不是一个 Markdown 文件，而是目录包：`SKILL.md` 写明触发边界、输入变量、流程与硬约束；`references/` 放品牌语气和事实溯源规则；`templates/` 定输出结构；`scripts/check_article.py` 做确定性校验。

关键在两个人工门。生成大纲后必须等人确认才写正文；成稿经人工复核后才算可交付，这个 skill 没有发布权限。

校验器输出 HIGH / WARN / INFO 三级报告，能拦住未解决占位符、营销套话、超长段落与缺失章节。

脚本判格式，人判事实。两者分开，才谈得上可验收：给定真实选题与素材，事实错误为零、确定性校验无高危项、人工改稿可控。

![样板目录包结构与两个人工门](images/sample-structure.svg)

### 五、边界，以及你现在该做什么

技能包带来便利，也带来新的风险。技能可以引导 Agent 执行脚本、调用外部工具，第三方技能包的质量与安全性会直接进入执行链（据上文两篇工具链周报与实战文章）。

安装或复用来路不明的技能前，先通读 `SKILL.md`，逐个检查 `scripts/` 里的代码，确认维护者与授权。

同时也要看清哪些能力正在被厂商吸收。上下文压缩、托管执行、任务恢复逐渐变成平台功能，纯靠拼接通用工具建立的价值会变薄。

真正抗替代的，是具体业务场景、领域知识、权限审计、成本控制和确定性交付（据 M5 的观点）。

给技术团队三条建议。第一，先选一个高频、可控的场景，把流程写成带变量和停止条件的目录包，别一次铺开十个。

第二，给每个技能配一个能跑的校验脚本和一组真实测试用例，把「感觉不错」换成可复核的输出。

第三，明确人工审批门和权限边界，尤其在涉及外发、发布、修改线上数据时，别把审批权交给模型。

## 配图建议

以下图片已内嵌于正文对应位置，选用前请人工确认。

| 位置 | 图片用途 | 文件 |
|---|---|---|
| 正文开头 | 主题锚点：散落片段组织成模块化目录包 | [agent-skills-cover.png](images/agent-skills-cover.png) |
| 正文 2 | 趋势时间线：倡议与工具链更新两条节点 | [timeline.svg](images/timeline.svg) |
| 正文 3 | 三层加载模型：L1 元数据 / L2 `SKILL.md` / L3 资源 | [progressive-disclosure.svg](images/progressive-disclosure.svg) |
| 正文 4 | 样板目录包结构与两个人工门 | [sample-structure.svg](images/sample-structure.svg) |

## 自检表

- [x] 所有事实均可追溯到已确认的 `${material}`（M1–M5）与本项目自有文件，无 `[需补充]`
- [x] 无营销套话，段落 ≤ 120 字
- [ ] 涉及医疗 / 金融 / 法律已标注「不构成专业建议」（本文不涉及该类表述）
- [x] `python scripts/check_article.py outputs/2026-12-28-agent-skills-sop/article.md --fail-on warn` 已运行，HIGH = 0
- [ ] 人工复核已完成，未执行任何发布动作
