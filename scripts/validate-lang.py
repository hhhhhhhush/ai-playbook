#!/usr/bin/env python3
"""validate-lang.py — 代码块语言标注自动校验
思路：标了 python 的用 ast.parse 验，标了 json 的用 json.loads 验；
      标成 text 的如果反而能被解析成 python/json，说明标错了。
"""
import os, re, glob, json, ast
from collections import Counter, defaultdict

DOCS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs")

blocks = []
for path in sorted(glob.glob(os.path.join(DOCS, "ch[0-9][0-9].md"))):
    lines = open(path, encoding="utf-8").read().split("\n")
    i = 0
    while i < len(lines):
        m = re.match(r"^```(\w*)$", lines[i].strip())
        if m:
            lang = m.group(1) or ""
            j = i + 1
            body = []
            while j < len(lines) and lines[j].strip() != "```":
                body.append(lines[j]); j += 1
            blocks.append({
                "file": os.path.basename(path),
                "line": i + 1,
                "lang": lang,
                "code": "\n".join(body),
                "head": next((l.strip() for l in body if l.strip()), "")[:50],
            })
            i = j + 1
            continue
        i += 1

def ok_json(c):
    try:
        v = json.loads(c)
        return isinstance(v, (dict, list))   # 只有对象/数组才算 JSON，单个字符串不算
    except Exception:
        return False

def ok_python(c):
    try: ast.parse(c); return True
    except Exception: return False

stats = Counter()
suspicious = []

for b in blocks:
    stats[b["lang"] or "(空)"] += 1
    c = b["code"]
    if b["lang"] == "json" and not ok_json(c):
        stats["json_解析失败"] += 1
    if b["lang"] == "python" and not ok_python(c):
        stats["python_解析失败(可能是片段)"] += 1
    # 标成 text 却能解析 → 疑似标错
    if b["lang"] in ("text", ""):
        if ok_json(c):
            suspicious.append((b, "其实是 JSON"))
        elif ok_python(c) and len([l for l in c.split("\n") if l.strip()]) >= 2:
            strip = re.sub(r"^\s*#.*$", "", c, flags=re.M).strip()
            has_code_kw = bool(re.search(
                r"(^\s*(def|class|for|while|if|return|import|from|with|try)\b)|([A-Za-z_]\w*\s*=\s*[\[\{(])|(\w+\()",
                strip, re.M))
            if has_code_kw:
                suspicious.append((b, "其实是 Python"))

print("=== 语言分布 ===")
for k, v in stats.most_common():
    print(f"  {k:28} {v}")

print(f"\n=== 疑似标错（标成 text 但能解析成代码）：{len(suspicious)} 个 ===")
for b, why in suspicious[:12]:
    print(f"  {b['file']}:{b['line']}  {why}  | {b['head']}")

out = os.path.join(os.path.dirname(DOCS), "scripts", "lang-report.json")
json.dump({"stats": dict(stats), "suspicious": [
    {"file": b["file"], "line": b["line"], "why": w, "head": b["head"]} for b, w in suspicious
]}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"\n报告: {out}")
