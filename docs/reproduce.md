# 复现指南（给同事）

这份文档让同事在 15 分钟内完整复现本项目：跑通校验器、看懂工程结构、产出一篇新成片并归档提交。

## 0. 先分清两种「复现」

| 目标 | 范围 | 耗时 |
|---|---|---|
| **A. 复现工程资产** | clone 仓库 → 跑校验器 → 查看示例成片与流程文档 | ~10 分钟 |
| **B. 复现一篇新成片** | 在 A 的基础上，按 skill 五步流程产出并归档一篇微信文章 | ~30 分钟 + 人工复核 |

建议先做 A 确认环境，再做 B。

---

## A. 复现工程资产

### A1. 环境自检（Git Bash）

```bash
git --version
python --version
```

- `python --version` 若报 `command not found`：本机 Python 不在系统 PATH。找到安装路径后临时加入，例如：
  ```bash
  export PATH="/c/Users/<你的用户名>/.workbuddy/binaries/python/versions/3.13.12:$PATH"
  ```
  或直接用绝对路径调用 `/c/.../python.exe scripts/check_article.py ...`。
  想永久生效，把该行追加到 `~/.bashrc`。
- Git Bash 粘贴快捷键是 **Shift + Insert** 或 **右键 → Paste**，`Ctrl + V` 无效。

### A2. 克隆仓库

```bash
cd /e
git clone https://github.com/BigSam0001/wechat-article-writer.git
cd wechat-article-writer
```

首次推送或克隆若弹认证窗口：选 **Sign in with a browser** → 浏览器点 **Authorize**，全程不用粘贴密码。GitHub 已禁用账号密码推送；用 PAT 时需勾 `repo` 权限。

### A3. 跑校验器（正例）

```bash
python scripts/check_article.py examples/sample-article.md --fail-on warn
python scripts/check_article.py examples/sample-article.md --json
```

预期：`Checked 1 file(s): HIGH 0, WARN 0, INFO 0`，退出码 `0`。

### A4. 看拦截效果（反例）

```bash
printf '正文有 [需补充] 和震惊内容\n' | python scripts/check_article.py - --json
```

预期：退出码 `1`，逐条点名 `unresolved-placeholder`、`clickbait`、`too-short` 与缺失章节。这是「确定性校验」的现场演示。

### A5. 读三份核心文档

| 文件 | 看什么 |
|---|---|
| `SKILL.md` | 触发契约、输入变量、流程、硬约束、loop contract |
| `docs/workflow.md` | 五步流程、渐进式披露、验收口径、版本路线 |
| `outputs/README.md` | 成片归档规范与脱敏要求 |

参考成片：`outputs/2026-12-28-sample/`（`article.md` + `fact-ledger.md` + `check-report.json`）。

---

## B. 复现一篇新成片

### B1. 准备输入（缺一不可）

- `${topic}` 选题
- `${material}` 事实素材（链接 / 笔记 / 数据）
- `${audience}` 目标读者
- 可选：`${tone:专业克制}`、`${word_count:1500}`

**任一必填缺失先提问，不编造素材。** 素材只引用链接或脱敏摘要，不提交未脱敏内部原文。

### B2. 按五步流程执行（见 `docs/workflow.md`）

1. **选题与大纲**：加载 `SKILL.md`，输出 3 个标题备选 + 结构大纲，**等人工确认**后再写正文。
2. **事实台账**：建 `outputs/YYYY-MM-DD-<短名>/fact-ledger.md`，每条事实绑定素材出处；无出处标 `[需补充]` 并退回补料。
3. **成稿**：此时才加载 `references/brand-voice.md`、`fact-rules.md`，按 `templates/article.md` 写 `article.md`。禁止补写素材之外的数据、案例、引语；每段 ≤ 120 字；禁用营销套话。
4. **确定性校验**：跑下一节的命令，生成 `check-report.json`；`HIGH > 0` 最多修订 2 轮，仍不通过交人工。
5. **人工复核**：核对事实、语气、合规；本 skill **无发布权限**，不代发。

### B3. 校验与归档

```bash
mkdir -p outputs/YYYY-MM-DD-<英文短名>
# 放入 article.md 与 fact-ledger.md 后：
python scripts/check_article.py outputs/YYYY-MM-DD-<英文短名>/article.md --json > outputs/YYYY-MM-DD-<英文短名>/check-report.json
python scripts/check_article.py outputs/YYYY-MM-DD-<英文短名>/article.md --fail-on warn
```

### B4. 提交（注意只暂存 outputs）

```bash
git pull
git add outputs/YYYY-MM-DD-<英文短名>/
git commit -m "output: add <英文短名> article run"
git push
```

---

## 常见坑（已实测，别重踩）

1. **`git add .` 会把未推送的 `.github/workflows/ci.yml` 捎上**，触发 `refusing to allow a Personal Access Token to create or update workflow ... without 'workflow' scope`，导致整次推送被拒。永远显式指定目录：`git add outputs/` 或 `git add docs/`。
2. **网页新建文件时**：在子目录里就只填文件名 `ci.yml`；在仓库根目录才填完整路径 `.github/workflows/ci.yml`。重复填会生成两层目录。
3. **提交前先 `git pull`**，否则网页有提交时本地会被 `non-fast-forward` 拒绝。
4. **CI 文件当前未上线**（`ci.yml` 为可选加分项），不影响校验器本地运行与成片交付。要补：网页根目录 → `+` → Create new file → 文件名 `.github/workflows/ci.yml`。
5. **仓库当前为 Public**，涉及公司内部口径时可改 Private：Settings → General → Danger Zone → Change repository visibility。

## 复现成功验收清单

- [ ] `git clone` 成功，16 个文件齐全
- [ ] 正例校验 `HIGH 0 / WARN 0 / INFO 0`，退出码 0
- [ ] 反例校验退出码 1，输出具体问题列表
- [ ] 能说出 `SKILL.md` 的触发边界与 `docs/workflow.md` 的两个人工门（大纲确认、人工复核）
- [ ] 能独立产出一篇成片三件套并推送到 `outputs/`
