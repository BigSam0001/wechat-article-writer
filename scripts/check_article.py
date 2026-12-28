#!/usr/bin/env python3
"""Deterministic checker for wechat-article-writer drafts.

Usage:
  python3 check_article.py draft.md
  python3 check_article.py draft.md --json
  python3 check_article.py draft.md --fail-on warn
  cat draft.md | python3 check_article.py -

Exit codes: 0 = pass, 1 = findings, 2 = usage error.
Standard library only.
"""
import argparse
import json
import re
import sys

HIGH, WARN, INFO = "HIGH", "WARN", "INFO"
RANK = {HIGH: 0, WARN: 1, INFO: 2}

VAGUE_HOOKS = ["震惊", "必看", "全网最", "绝对", "不看后悔", "赶紧收藏"]
SECTIONS = {
    "titles": "标题备选",
    "abstract": "摘要",
    "body": "正文",
    "images": "配图建议",
    "checklist": "自检表",
}
PLACEHOLDER = re.compile(r"\[需补充\]|\$\{[a-zA-Z0-9_]+\}")
BARE_URL = re.compile(r"(?<![(\[])(https?://\S+)")
H1 = re.compile(r"^#\s+(?!#)")
FENCE = re.compile(r"^\s*(```|~~~)")


def count_words(text):
    return len(re.findall(r"[\u4e00-\u9fff]|[A-Za-z0-9]+", text))


def check_text(text, name, max_paragraph=120, min_words=800, max_words=2500):
    findings = []
    lines = text.replace("\r\n", "\n").split("\n")

    def add(line, severity, rule, message):
        findings.append({"file": name, "line": line, "severity": severity,
                         "rule": rule, "message": message})

    in_fence = False
    body_lines = []
    h1_count = 0
    for idx, raw in enumerate(lines, 1):
        if FENCE.match(raw):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if H1.match(raw):
            h1_count += 1
        code_free = re.sub(r"`[^`]*`", "", raw)
        for m in PLACEHOLDER.finditer(code_free):
            add(idx, HIGH, "unresolved-placeholder",
                f"未解决占位符或待补事实: {m.group(0)}")
        for m in BARE_URL.finditer(raw):
            add(idx, WARN, "bare-url", f"裸链接: {m.group(0)[:60]}")
        for hook in VAGUE_HOOKS:
            if hook in raw:
                add(idx, WARN, "clickbait", f"营销套话: {hook}")
        body_lines.append(raw)

    text_body = "\n".join(body_lines)
    words = count_words(text_body)
    if h1_count > 1:
        add(0, WARN, "multiple-h1", f"出现 {h1_count} 个 H1，公众号成稿只需一个")
    for para in re.split(r"\n\s*\n", text_body):
        para = para.strip()
        if not para or para.startswith("#") or para.startswith("|"):
            continue
        if count_words(para) > max_paragraph:
            add(0, WARN, "long-paragraph",
                f"段落 {count_words(para)} 字，超过 {max_paragraph} 字上限")
    if words < min_words:
        add(0, WARN, "too-short", f"正文 {words} 字，低于下限 {min_words}")
    if words > max_words:
        add(0, WARN, "too-long", f"正文 {words} 字，超过上限 {max_words}")

    for key, label in SECTIONS.items():
        if label not in text_body:
            add(0, INFO, f"missing-{key}", f"缺少「{label}」章节")
    head_part = text_body.split("## 摘要", 1)[0]
    title_options = len(re.findall(r"(?m)^\s*\d+\.\s+\S", head_part))
    if 0 < title_options < 3:
        add(0, INFO, "few-title-options", f"标题备选只有 {title_options} 个，需 3 个")

    findings.sort(key=lambda f: (f["line"], RANK[f["severity"]], f["rule"]))
    counts = {HIGH: 0, WARN: 0, INFO: 0}
    for f in findings:
        counts[f["severity"]] += 1
    return {"files": 1, "words": words, "counts": counts, "findings": findings}


def main():
    p = argparse.ArgumentParser(description="Check a WeChat article draft.")
    p.add_argument("paths", nargs="+", help="Markdown file(s), or '-' for stdin")
    p.add_argument("--json", action="store_true")
    p.add_argument("--fail-on", choices=["high", "warn"], default="high")
    p.add_argument("--max-paragraph", type=int, default=120)
    p.add_argument("--min-words", type=int, default=800)
    p.add_argument("--max-words", type=int, default=2500)
    args = p.parse_args()

    total = {HIGH: 0, WARN: 0, INFO: 0}
    all_findings = []
    for path in args.paths:
        try:
            text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8", errors="replace").read()
        except OSError as e:
            print(f"Cannot read {path}: {e}", file=sys.stderr)
            return 2
        r = check_text(text, path, args.max_paragraph, args.min_words, args.max_words)
        for k in total:
            total[k] += r["counts"][k]
        all_findings.extend(r["findings"])

    result = {"files": len(args.paths), "counts": total, "findings": all_findings}
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Checked {result['files']} file(s): HIGH {total[HIGH]}, WARN {total[WARN]}, INFO {total[INFO]}")
        for f in all_findings:
            print(f"  {f['file']}:{f['line']} [{f['severity']}] {f['rule']}: {f['message']}")
        print("Automated checks cover only part of quality; verify facts against source material by hand.")
    if total[HIGH] or (args.fail_on == "warn" and total[WARN]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
