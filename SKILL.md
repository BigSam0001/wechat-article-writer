---
name: wechat-article-writer
description: 根据选题与事实素材生成符合公众号规范的 Markdown 成稿，含标题备选、摘要、正文、配图建议与事实自检表。当用户要求「写公众号文章 / 推文 / 选题成文」时使用；不用于代发、排版上传或素材采集，用户只需直接问答时也不使用。
---
# 微信公众号文章写作

## 输入契约
- `${topic}`（必填）：选题
- `${material}`（必填）：事实素材（链接 / 笔记 / 数据）
- `${audience}`（必填）：目标读者
- `${tone:专业克制}` / `${word_count:1500}`：可选，带默认值
- 任一必填缺失：先提问，不编造素材。

## 流程（prompt chaining）
1. 输出 3 个标题备选 + 结构大纲，等待人工确认后再写正文
2. 建立事实台账：每条事实标注其在 `${material}` 中的出处；无出处标 `[需补充]`
3. 按 `templates/article.md` 与 `references/brand-voice.md` 成稿
4. 运行 `scripts/check_article.py`，输出 HIGH / WARN / INFO 报告
5. 交付成稿 + 校验报告 + 人工复核清单；本 skill 无发布权限

## 硬约束
- 只使用 `${material}` 内的事实，禁止补写数据、案例、引语
- 每段 ≤ 120 字；关键结论前置；禁用营销套话（见 `references/brand-voice.md`）
- 涉及医疗 / 金融 / 法律表述须标注「不构成专业建议」
- 无法运行的检查要显式说明，不得假装通过

## Loop contract
| 字段 | 取值 |
|---|---|
| goal | 产出事实 100% 可溯源、格式与语气合规的公众号成稿 |
| state | 已确认大纲 + 事实台账 + 校验报告（不存模型私有推理） |
| actions | 读取素材、生成大纲 / 正文、运行 checker；不含发布 / 外发 / 改线上文档 |
| observations | checker 输出 + 人工复核意见（外部信号，不是模型自评） |
| evaluator | 确定性脚本判格式与禁用词；独立 reviewer 判事实与语气（maker / checker 分离） |
| success | HIGH = 0、事实全部溯源、人工确认 |
| failure | 素材冲突或不足 → 退回复料，不靠猜补齐 |
| budget | 最多 2 轮修订，超限即升级人工 |

## 退出
`HIGH > 0` 或事实未 100% 溯源 → 修订最多 2 轮；仍未通过 → 交人工，不硬交稿。
