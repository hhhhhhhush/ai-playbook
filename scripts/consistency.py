#!/usr/bin/env python3
"""consistency.py — 全文一致性检查
1. 术语大小写写法是否统一（token/Token、GitHub/Github 等）
2. 跨章引用「第 N 章」是否落在 0–12 范围内
3. 图片引用是否真实存在于 docs/public
4. Lab 编号是否与所在章号一致
"""
import os, re, glob, json
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
PUB = os.path.join(DOCS, "public")

files = sorted(glob.glob(os.path.join(DOCS, "ch[0-9][0-9].md")))
issues = defaultdict(list)
notes = []


def prose(text: str) -> str:
    """去掉代码块与行内代码，只留正文——术语与标题检查都基于它。"""
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"`[^`\n]+`", "", text)
    # 链接与图片：只保留可读文字，丢掉 URL/路径（one-api、/images/rag.svg 都在这里）
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return text

# ---- 1. 术语写法统一（同一术语出现多种大小写时提示）----
CANON = {
    "token": ["token", "Token", "TOKEN"],
    "api": ["API", "Api", "api"],
    "mcp": ["MCP", "Mcp", "mcp"],
    "rag": ["RAG", "Rag", "rag"],
    "github": ["GitHub", "Github", "github"],
    "ollama": ["Ollama", "ollama"],
    "docker": ["Docker", "docker"],
    "python": ["Python", "python"],
    "javascript": ["JavaScript", "Javascript", "javascript"],
    "sql": ["SQL", "Sql", "sql"],
    "ctf": ["CTF", "Ctf", "ctf"],
}

variants = defaultdict(lambda: defaultdict(int))
for path in files:
    text = prose(open(path, encoding="utf-8").read())
    for canon, forms in CANON.items():
        for form in forms:
            # 用词边界，避免 tokenizer 里的 token 被误计
            # one-api / new-api / mcp-arch 这类标识符不算术语出现
            n = len(re.findall(
                rf"(?<![A-Za-z0-9_/-]){re.escape(form)}(?![A-Za-z0-9_/-])", text))
            if n:
                variants[canon][form] += n

for canon, counts in variants.items():
    major = max(counts, key=counts.get)
    others = {k: v for k, v in counts.items() if k != major}
    if others:
        notes.append(
            f"{canon}: 主流写法 {major}({counts[major]})，另有 " +
            "、".join(f"{k}({v})" for k, v in others.items())
        )

# ---- 2. 跨章引用 ----
for path in files:
    name = os.path.basename(path)
    text = open(path, encoding="utf-8").read()
    refs = set(int(m) for m in re.findall(r"第\s*(\d{1,2})\s*章", text))
    for r in refs:
        if r > 12:
            issues["跨章引用越界"].append(f"{name}: 引用了「第 {r} 章」，但只有 0–12 章")

# ---- 3. 图片引用存在性 ----
for path in files:
    name = os.path.basename(path)
    text = open(path, encoding="utf-8").read()
    for ref in re.findall(r"!\[[^\]]*\]\((/[^)\s]+)\)", text):
        target = os.path.join(PUB, ref.lstrip("/"))
        if not os.path.exists(target):
            issues["图片引用缺失"].append(f"{name}: {ref}")

# ---- 4. Lab 编号与章号一致 ----
for path in files:
    name = os.path.basename(path)
    m = re.match(r"ch(\d{2})\.md", name)
    if not m:
        continue
    ch = int(m.group(1))
    text = open(path, encoding="utf-8").read()
    labs = re.findall(r"Lab\s*(\d+)-(\d+)", text)
    for a, b in labs:
        if int(a) != ch:
            issues["Lab 编号错位"].append(f"{name}: 出现 Lab {a}-{b}，章号应为 {ch}")

# ---- 5. 空标题 / 重复 H1 ----
for path in files:
    name = os.path.basename(path)
    text = prose(open(path, encoding="utf-8").read())
    # 用 prose() 去掉代码块，避免把 Python 注释 "# 写入" 误判成一级标题
    h1 = re.findall(r"^#\s+(.+)$", prose(text), re.M)
    if len(h1) != 1:
        issues["H1 数量异常"].append(f"{name}: 有 {len(h1)} 个一级标题")
    for line in re.findall(r"^(#{2,6})\s*$", text, re.M):
        issues["空标题"].append(f"{name}: 存在空标题行")

# ---- 输出 ----
print("=== 术语写法统计 ===")
for canon, counts in sorted(variants.items()):
    print(f"  {canon:12}", "  ".join(f"{k}={v}" for k, v in sorted(counts.items(), key=lambda x: -x[1])))

print("\n=== 提示（不算问题）===")
if notes:
    print("  术语大小写差异 —— 标题、句首、专有标识符的大小写属正常用法，仅供人工扫一眼：")
    for n in notes:
        print("   ·", n)
else:
    print("  无")

print("\n=== 检查结果 ===")
if not issues:
    print("  未发现一致性问题 ✓")
else:
    for kind, items in issues.items():
        print(f"\n[{kind}] {len(items)} 条")
        for it in items[:10]:
            print("  -", it)
        if len(items) > 10:
            print(f"  … 另有 {len(items)-10} 条")

out = os.path.join(ROOT, "scripts", "consistency-report.json")
json.dump({k: v for k, v in issues.items()}, open(out, "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"\n报告已写入: {out}")
