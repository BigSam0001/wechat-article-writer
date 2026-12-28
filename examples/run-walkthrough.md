# 实例全过程对照：一篇公众号文章怎么落地

本文件拆解真实 run `outputs/2026-12-28-agent-skills-sop/`，让新人看清「喂什么进去 → 每一步出什么 → 怎么验收」。所有产物均在该目录中可查。

## 输入（B1 输入契约）

| 变量 | 本次取值 |
|---|---|
| `${topic}` | 2026 年底 Agent Skills / MCP Skills 合流，提示词工程如何沉淀为可复用、可验收的团队资产 |
| `${audience}` | 公众号泛技术读者 |
| `${tone}` | 专业克制（默认） |
| `${word_count}` | 1500（默认） |
| `${material}` | M1–M5 五条真实检索来源，用户确认后成为唯一事实来源 |

素材清单与口径提醒见 [`../outputs/2026-12-28-agent-skills-sop/fact-ledger.md`](../outputs/2026-12-28-agent-skills-sop/fact-ledger.md)。

## 五步产物对照

| 步骤 | 动作 | 本 run 的产物 |
|---|---|---|
| 1 选题与大纲 | 出 3 个标题备选 + 5 节大纲，**等人工确认** | 选定标题 1：《别再堆 Prompt 了：2026 年底，Agent Skills 正在变成团队的「可执行 SOP」》；受众由 FDE 改为泛技术读者；M1–M5 全部采纳 |
| 2 事实台账 | 每条事实绑定出处 | `fact-ledger.md`：13 条外部事实 + 4 条本项目自有事实，逐条标来源与核验提醒 |
| 3 成稿 | 加载 `references/brand-voice.md`、`fact-rules.md`，按模板写作 | `article.md`：摘要 + 5 节正文 + 4 张内嵌配图 + 配图建议 + 自检表 |
| 4 确定性校验 | 运行 checker，保存 JSON | `check-report.json`：`HIGH 0 / WARN 0 / INFO 0`，退出码 0 |
| 5 人工复核与归档 | 核对事实、语气、合规，归档 | `review.md`：6 项待人工复核清单；自检表最后一项未勾选，未执行发布 |

## 配图怎么配

| 位置 | 文件 | 做法 |
|---|---|---|
| 正文开头 | `images/agent-skills-cover.png` | AI 生成概念封面，无文字 |
| 正文 2 末 | `images/timeline.svg` | SVG 精确文字：12/07 倡议与 12/17–18 更新 |
| 正文 3 末 | `images/progressive-disclosure.svg` | SVG 精确文字：L1 / L2 / L3 三层加载 |
| 正文 4 末 | `images/sample-structure.svg` | SVG 精确文字：目录包与两个人工门 |

原因：架构图与时间线需要精确中文，生成式图片容易错字，故概念图用 AI、结构图用 SVG。

## 复现命令

```bash
# 1. 查看校验结果
python scripts/check_article.py outputs/2026-12-28-agent-skills-sop/article.md --fail-on warn

# 2. 看校验器如何拦问题稿
printf '正文有 [需补充] 和震惊内容\n' | python scripts/check_article.py - --json

# 3. 归档自己的新 run
mkdir -p outputs/YYYY-MM-DD-<英文短名>
# 放入 article.md、fact-ledger.md 后：
python scripts/check_article.py outputs/YYYY-MM-DD-<英文短名>/article.md --json > outputs/YYYY-MM-DD-<英文短名>/check-report.json
git pull
git add outputs/YYYY-MM-DD-<英文短名>/
git commit -m "output: add <英文短名> article run"
git push
```

## 这个 run 证明了什么

- **可复现**：输入 → 五步 → 归档，每步都有文件可查，不靠口头交接。
- **可判定**：格式与占位符由脚本判，事实与语气由人判，maker / checker 分离。
- **有边界**：两个人工门、无发布权限、内部素材不入库。

未完成的只有 `review.md` 中标注的日期 / 版本号人工核验，以及可选 CI 自动校验。
