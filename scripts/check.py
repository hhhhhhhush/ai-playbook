#!/usr/bin/env python3
"""check.py — 章节结构完整性检查
对照「七件套」铁律，逐章核验必备区块；缺项直接列出来。
用法：python3 scripts/check.py [--strict]
"""
import os, re, sys, glob, json

DOCS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs")

# (键, 人类可读名, 匹配规则)
PARTS = [
    ("h1", "章标题", r"^#\s+第\s*\d+\s*章"),
    ("opening", "开场故事", r"^##\s*开场|^##\s*开场：|^##\s*开场:"),
    ("sections", "分节(≥5)", None),          # 单独统计
    ("pitfall", "踩坑实录", r"^##+\s*踩坑"),
    ("lab", "Lab 实验", r"^##+\s*Lab\s*\d+-\d+"),
    ("checklist", "自检清单", r"^##+\s*本章自检清单|^##+\s*自检清单"),
    ("takeaway", "一句话记住", r"^##+\s*一句话记住"),
    ("further", "延伸阅读", r"^##+\s*延伸阅读"),
    ("readmark", "ReadMark 组件", r"<MarkRead\s*/>"),
    ("quiz", "Quiz 组件", r"<ChapterQuiz\s*/>"),
    ("industry", "行业观察", r"^##+\s*行业观察"),
]

rows = []
problems = []

# 只检查正文章节；changelog 已移出 docs（不在站点里）
files = sorted(
    f for f in glob.glob(os.path.join(DOCS, "ch[0-9][0-9].md"))
    if not f.endswith("ch12.md")
)

# 行业观察只在 ch03–ch11（v1.2 加的 9 篇彩蛋）
HAS_INDUSTRY = {f"ch{i:02d}.md" for i in range(3, 12)}
for path in files:
    name = os.path.basename(path)
    text = open(path, encoding="utf-8").read()
    cn = len(re.findall(r"[\u4e00-\u9fff]", text))
    row = {"file": name, "cn": cn, "missing": []}

    for key, label, pat in PARTS:
        if key == "industry" and name not in HAS_INDUSTRY:
            continue
        if key == "sections":
            n = len(re.findall(r"^##\s+", text, re.M))
            row["sections"] = n
            if n < 5:
                row["missing"].append(f"{label}:{n}")
            continue
        ok = bool(re.search(pat, text, re.M))
        row[key] = ok
        if not ok:
            row["missing"].append(label)

    if row["missing"]:
        problems.append((name, row["missing"]))
    rows.append(row)

print(f"{'文件':12} {'汉字':>6} {'分节':>4}  缺失项")
print("-" * 72)
for r in rows:
    miss = "、".join(r["missing"]) if r["missing"] else "—"
    print(f'{r["file"]:12} {r["cn"]:>6} {r.get("sections",0):>4}  {miss}')

total_cn = sum(r["cn"] for r in rows)
print("-" * 72)
print(f"章节数: {len(rows)} | 汉字合计: {total_cn:,}")

# 字数检查：不设上限（用户 2026-10-30 明确"字数没有限制"），只提示可能偏薄的章节
THIN = [(r["file"], r["cn"]) for r in rows if r["cn"] < 3000]
if THIN:
    print("\n偏薄章节（< 3,000 汉字，仅供参考，导航章可忽略）：")
    for f, c in THIN:
        print(f"  {f}: {c} 汉字")
print("\n字数上限：无。标准是读懂/读透/有感悟/有趣味，不是字数。")

if problems:
    print(f"\n结构缺项 {len(problems)} 章：")
    for f, m in problems:
        print(f"  {f}: {'、'.join(m)}")
else:
    print("\n所有章节结构完整 ✓")

# 汇总 JSON，供其他脚本复用
out = os.path.join(os.path.dirname(DOCS), "scripts", "check-report.json")
json.dump({"chapters": rows, "total_cn": total_cn, "problems": problems},
          open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"\n报告已写入: {out}")

sys.exit(1 if (problems and "--strict" in sys.argv) else 0)
