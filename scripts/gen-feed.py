#!/usr/bin/env python3
"""生成 RSS 2.0 feed：读 docs/ch*.md 的 h1 与首段摘要，输出 docs/public/feed.xml（不含更新日志）"""
import os, re, html, json, datetime

DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
OUT = os.path.join(DOCS, "public", "feed.xml")
SITE = "https://ai-playbook-nfg.pages.dev"
# 日期不写死：取章节文件自身的修改时间，改哪章 feed 就跟到哪章（AGENTS 3.5 活数据铁律）

files = sorted(f for f in os.listdir(DOCS) if re.fullmatch(r"ch\d{2}\.md", f))

items = []
for f in files:
    s = open(os.path.join(DOCS, f), encoding="utf-8").read()
    m = re.search(r"^#\s+(.+)$", s, re.M)
    title = m.group(1).strip() if m else f[:-3]
    body = s[m.end():] if m else s
    # 取第一段非空、非图片、非标题的正文
    desc = ""
    for para in body.split("\n\n"):
        p = para.strip()
        if not p or p.startswith("!") or p.startswith("#") or p.startswith("```"):
            continue
        if "预计阅读" in p or "本章产出" in p or "全文约" in p:
            continue
        p = re.sub(r"[*`>\[\]]", "", p)
        p = re.sub(r"\(http[^)]*\)", "", p)
        if len(p) > 20:
            desc = p[:180].replace("\n", " ")
            break
    slug = f[:-3]
    url = f"{SITE}/{slug}.html" if slug != "index" else SITE + "/"
    src = os.path.join(DOCS, f)
    mtime = datetime.datetime.utcfromtimestamp(os.path.getmtime(src))
    items.append({
        "title": title,
        "link": url,
        "guid": url,
        "desc": desc,
        "date": mtime.strftime("%a, %d %b %Y %H:%M:%S +0000"),
        "mtime": mtime,
    })

LATEST = max([it["mtime"] for it in items]) if items else datetime.datetime.utcnow()

parts = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">',
         '<channel>',
         f'<title>AI 通关手册</title>',
         f'<link>{SITE}/</link>',
         f'<description>从 0 到 1 学透 AI：原理讲透、工具会用、动手能做、边界清楚</description>',
         f'<language>zh-CN</language>',
         f'<lastBuildDate>{LATEST.strftime("%a, %d %b %Y %H:%M:%S +0000")}</lastBuildDate>',
         f'<atom:link href="{SITE}/feed.xml" rel="self" type="application/rss+xml" />']

for it in items:
    parts.append("<item>")
    parts.append(f'<title>{html.escape(it["title"])}</title>')
    parts.append(f'<link>{it["link"]}</link>')
    parts.append(f'<guid isPermaLink="true">{it["guid"]}</guid>')
    parts.append(f'<pubDate>{it["date"]}</pubDate>')
    parts.append(f'<description>{html.escape(it["desc"])}</description>')
    parts.append("</item>")

parts += ["</channel>", "</rss>"]
open(OUT, "w", encoding="utf-8").write("\n".join(parts) + "\n")
print(json.dumps({"条目": len(items), "输出": OUT, "字节": os.path.getsize(OUT)}, ensure_ascii=False))
