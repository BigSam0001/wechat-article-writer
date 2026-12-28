# 成片归档规范

每产出一篇微信文章，建一个独立目录：`outputs/YYYY-MM-DD-<选题英文短名>/`

```text
outputs/2026-12-28-sample/
  article.md          # 成片：标题备选 + 摘要 + 正文 + 配图建议 + 自检表
  fact-ledger.md      # 事实台账：每条事实对应输入素材出处
  check-report.json   # 校验器输出（--json 重定向）
  review.md           # 可选：人工复核意见与改稿记录
```

## 每条 run 的元数据

在 `article.md` 或单独的 `metadata.md` 中记录：

- 选题 `topic`、目标读者 `audience`、语气 `tone`
- 素材来源 `${material}`（**只写链接或脱敏摘要，不提交未脱敏内部原文**）
- 使用模型 / 工具版本、迭代轮次、人工复核人、验收结果

## 提交前检查

```bash
python scripts/check_article.py outputs/<run>/article.md --json > outputs/<run>/check-report.json
git status -sb
git add outputs/
git commit -m "output: add <选题短名> article run"
git push
```

**只 `git add outputs/`，不要 `git add .`**——仓库根目录还有暂未推送的 `.github/workflows/ci.yml`，一并暂存会被 Token 权限拒绝。

## 流程文档

方法论与操作步骤见 `docs/workflow.md`。
