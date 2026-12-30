#!/usr/bin/env python3
"""深度静态检查：图片真实性、alt、锚点、meta、组件痕迹、代码块、表格"""
import os, re, json
from bs4 import BeautifulSoup

HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, "..", "docs", ".vitepress", "dist")
SRC = os.path.join(HERE, "..", "docs")

pages = sorted(f for f in os.listdir(DIST) if f.endswith(".html"))
issues = []
stats = {"pages": 0, "img": 0, "img_missing": 0, "img_noalt": 0,
         "anchors": 0, "anchor_dead": 0, "code_blocks": 0, "tables": 0,
         "terms": 0, "zoomable": 0, "reading_time": 0, "og_image": 0,
         "empty_links": 0, "ext_links": 0}

for f in pages:
    html = open(os.path.join(DIST, f), encoding="utf-8").read()
    s = BeautifulSoup(html, "html.parser")
    stats["pages"] += 1

    # 1. 图片真实性与 alt
    for img in s.find_all("img"):
        src = img.get("src", "")
        stats["img"] += 1
        # alt="" 是装饰图的正确写法（WCAG），只在属性完全缺失时算问题
        if img.get("alt") is None:
            stats["img_noalt"] += 1
            issues.append(("img_alt_attr_missing", f, src[:60]))
        if src.startswith("/"):
            p = os.path.join(DIST, src.lstrip("/"))
            if not os.path.exists(p):
                stats["img_missing"] += 1
                issues.append(("img_missing", f, src))

    # 2. 页内锚点
    ids = {t.get("id") for t in s.find_all(attrs={"id": True})}
    for a in s.find_all("a", href=True):
        h = a["href"]
        if h.startswith("#") and len(h) > 1:
            stats["anchors"] += 1
            if h[1:] not in ids:
                stats["anchor_dead"] += 1
                issues.append(("anchor_dead", f, h))
        elif h.startswith("/") and "#" in h:
            stats["anchors"] += 1
            path, frag = h.split("#", 1)
            tgt = os.path.join(DIST, (path or "/index.html").lstrip("/"))
            if os.path.exists(tgt) and frag:
                th = open(tgt, encoding="utf-8").read()
                if f'id="{frag}"' not in th:
                    stats["anchor_dead"] += 1
                    issues.append(("anchor_dead_cross", f, h))
        if h.strip() in ("", "#"):
            stats["empty_links"] += 1
            issues.append(("empty_link", f, repr(h)))

    # 3. 代码块与表格
    stats["code_blocks"] += len(s.find_all("pre"))
    stats["tables"] += len(s.find_all("table"))

    # 4. 组件痕迹
    if "data-term" in html or 'class="term' in html:
        stats["terms"] += 1
    if "medium-zoom" in html or 'class="zoom' in html:
        stats["zoomable"] += 1
    if "预计阅读" in html:
        stats["reading_time"] += 1

    # 5. og:image
    og = s.find("meta", attrs={"property": "og:image"})
    if og:
        stats["og_image"] += 1
        v = og.get("content", "")
        if v.startswith("http"):
            local = v.split("ai-playbook-nfg.pages.dev")[-1]
            if local and not os.path.exists(os.path.join(DIST, local.lstrip("/"))):
                issues.append(("og_image_missing_file", f, local))

print("=== 统计 ===")
for k, v in stats.items():
    print(f"{k:18} {v}")

print("\n=== 问题汇总（按类型计数）===")
from collections import Counter
c = Counter(i[0] for i in issues)
for k, v in c.most_common():
    print(f"{k:22} {v}")

print("\n=== 明细（最多 25 条）===")
for i in issues[:25]:
    print(i)

# 6. 源文件层面：md 里的 frontmatter / 图片引用
print("\n=== 源文件检查 ===")
mds = sorted(f for f in os.listdir(SRC) if f.endswith(".md"))
missing_src = 0
for m in mds:
    t = open(os.path.join(SRC, m), encoding="utf-8").read()
    for ref in re.findall(r"!\[[^\]]*\]\((/[^)]+)\)", t):
        p = os.path.join(SRC, "public", ref.lstrip("/"))
        if not os.path.exists(p):
            missing_src += 1
            print("  源文件图片缺失:", m, ref)
print("md 文件数:", len(mds), "| 源引用缺失:", missing_src)
