#!/usr/bin/env python3
"""auto-lang.py — 给未标语言的代码块补语言标识
按内容启发式判断：bash / python / json / javascript / sql / html / text
只改 ``` 这一行，不动代码内容。
"""
import os, re, glob, json
from collections import Counter

DOCS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs")

SHELL_HINTS = [
    r"^\s*\$ ", r"^\s*(sudo|apt|apt-get|yum|dnf|brew|pip3?|npm|npx|pnpm|yarn|git|docker|curl|wget|cd|ls|mkdir|rm|cp|mv|chmod|export|cat|grep|tail|head|ps|kill|systemctl|ollama|lms|wrangler|python3? -m|uv|conda|source|echo|sed|awk|ssh|scp)\b",
]
PY_HINTS = [r"^\s*(def|class|import|from|async def)\s", r"^\s*print\(", r"^\s*if __name__"]
JS_HINTS = [r"\bconst\s+\w+\s*=", r"\blet\s+\w+\s*=", r"=>\s*\{", r"function\s*\w+\s*\(", r"require\(", r"import .* from "]
JSON_HINTS = [r'^\s*\{\s*$', r'^\s*"[^"]+"\s*:', r'^\s*[\{\[]']
SQL_HINTS = [r"(?i)\b(SELECT|INSERT INTO|UPDATE|DELETE FROM|CREATE TABLE|ALTER TABLE|WHERE)\b"]
HTML_HINTS = [r"^\s*<(!DOCTYPE|html|div|span|head|body)", r"</\w+>"]
YAML_HINTS = [r"^\s*[\w-]+:\s*\S", r"^\s*-\s+\w"]


def guess(code: str) -> str:
    lines = [l for l in code.split("\n") if l.strip()]
    if not lines:
        return "text"
    sample = "\n".join(lines[:40])

    def score(pats):
        return sum(1 for l in lines if any(re.search(p, l) for p in pats))

    sh = score(SHELL_HINTS)
    py = score(PY_HINTS)
    js = score(JS_HINTS)
    jn = score(JSON_HINTS)
    sq = score(SQL_HINTS)
    ht = score(HTML_HINTS)
    ya = score(YAML_HINTS)

    # shell 命令行占比高时优先判 bash
    if sh >= max(1, len(lines) * 0.4) and sh >= py:
        return "bash"
    if py >= 1 and py >= js:
        return "python"
    if sq >= 1:
        return "sql"
    if ht >= 1:
        return "html"
    if js >= 1:
        return "javascript"
    if jn >= 1 and sample.strip().startswith(("{", "[")):
        return "json"
    if ya >= 2:
        return "yaml"
    if sh >= 1:
        return "bash"
    return "text"


counter = Counter()
changed_files = 0
total_blocks = 0

for path in sorted(glob.glob(os.path.join(DOCS, "ch[0-9][0-9].md"))):
    lines = open(path, encoding="utf-8").read().split("\n")
    out = []
    i = 0
    n_changed = 0
    while i < len(lines):
        line = lines[i]
        if line.strip() == "```":  # 开块，无语言
            # 收集到下一个 ```
            j = i + 1
            body = []
            while j < len(lines) and lines[j].strip() != "```":
                body.append(lines[j])
                j += 1
            if j < len(lines):
                lang = guess("\n".join(body))
                out.append("```" + lang)
                out.extend(body)
                out.append("```")
                counter[lang] += 1
                total_blocks += 1
                n_changed += 1
                i = j + 1
                continue
        out.append(line)
        i += 1

    if n_changed:
        open(path, "w", encoding="utf-8").write("\n".join(out))
        changed_files += 1
    # 统计已有语言的块
    for m in re.findall(r"^```(\w+)", "\n".join(out), re.M):
        if m:
            counter[m] += 1

print(json.dumps({
    "改动文件": changed_files,
    "补标注的代码块": total_blocks,
    "语言分布": dict(counter.most_common()),
}, ensure_ascii=False, indent=1))
