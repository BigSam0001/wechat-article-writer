# 从这里开始：实例 + 操作手册

本仓库的交付重点不是框架，是**跑通的实例**和**照着就能做的操作手册**。

## 一、看实例（真实产出，不是模板）

| 内容 | 直达链接 |
|---|---|
| **完整图文成片**（4 张图内嵌正文） | [`outputs/2026-12-28-agent-skills-sop/article.md`](outputs/2026-12-28-agent-skills-sop/article.md) |
| **实例全过程对照**（输入 → 五步产物 → 校验 → 复核） | [`examples/run-walkthrough.md`](examples/run-walkthrough.md) |
| 事实台账 / 校验报告 / 人工复核清单 | 同目录 `fact-ledger.md` / `check-report.json` / `review.md` |
| 最小模板样例（用于对照校验器拦截效果） | [`examples/sample-article.md`](examples/sample-article.md) |

## 二、照操作手册做一遍（15 分钟）

**操作手册**：[`docs/reproduce.md`](docs/reproduce.md) —— 环境自检、clone、跑校验、产出新成片、归档提交，含已踩过的 5 个坑。

最短路径：

```bash
git clone https://github.com/BigSam0001/wechat-article-writer.git
cd wechat-article-writer
python scripts/check_article.py outputs/2026-12-28-agent-skills-sop/article.md --fail-on warn
```

预期输出：`Checked 1 file(s): HIGH 0, WARN 0, INFO 0`，退出码 `0`。

再跑一次反例，看校验器怎么拦问题稿：

```bash
printf '正文有 [需补充] 和震惊内容\n' | python scripts/check_article.py - --json
```

## 三、五步生产流程（速查）

| 步 | 动作 | 门控 |
|---|---|---|
| 1 | 收齐 `${topic}` `${material}` `${audience}`，出 3 个标题备选 + 大纲 | **人工确认**后才写正文 |
| 2 | 建 `fact-ledger.md`，每条事实绑定素材出处 | 缺料退回，不猜 |
| 3 | 按 `references/brand-voice.md` 与 `templates/article.md` 成稿 | — |
| 4 | 跑 `scripts/check_article.py`，生成 `check-report.json` | `HIGH = 0` 才放行 |
| 5 | 人工复核事实、语气、合规，归档 `outputs/<日期>-<短名>/` | **人工复核**，本 skill 无发布权限 |

完整契约与 loop contract 见 [`SKILL.md`](SKILL.md)、[`docs/workflow.md`](docs/workflow.md)。

## 四、验收口径

给定 5 个真实选题与素材：3 个以上一次通过确定性校验（`HIGH = 0`），事实错误 0 条，人工改稿 ≤ 15 分钟 / 篇。

## 五、注意

- 提交时**只 `git add outputs/` 或 `git add docs/`**，不要 `git add .`。
- 本仓库为 Public，内部需求原文、截图、预算口径放本地 `internal/`（已加入 `.gitignore`），不入库。
