#!/usr/bin/env python3
"""全站体检：标题、H1、图片、内部链接、组件、结构完整性"""
import os, re, json
from bs4 import BeautifulSoup

HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, "..", "docs", ".vitepress", "dist")

pages = sorted(f for f in os.listdir(DIST) if f.endswith(".html"))
report = []
all_links = {}
dead = []

for f in pages:
    html = open(os.path.join(DIST, f), encoding="utf-8").read()
    s = BeautifulSoup(html, "html.parser")
    title = (s.title.string or "").strip() if s.title else ""
    h1 = s.find("h1")
    h1t = h1.get_text().strip() if h1 else ""
    main = s.find("div", class_="vp-doc") or s.find("main")
    text = main.get_text() if main else ""
    chars = len(re.sub(r"\s", "", text))
    imgs = [i.get("src", "") for i in s.find_all("img")]
    links = {a.get("href") for a in s.find_all("a") if a.get("href")}
    internal = {l for l in links if l.startswith("/") and not l.startswith("//")}
    all_links[f] = internal
    has_quiz = "ap-quiz" in html
    has_mark = "ap-mark" in html
    has_prog = "ap-progress" in html
    report.append({
        "page": f, "title": title, "h1": h1t, "wordlike": chars,
        "img": len(imgs), "links": len(internal),
        "quiz": has_quiz, "mark": has_mark, "progress": has_prog,
    })

# 死链检查
for f, links in all_links.items():
    for l in links:
        path = l.split("#")[0].split("?")[0]
        if not path or path == "/":
            target = os.path.join(DIST, "index.html")
        else:
            target = os.path.join(DIST, path.lstrip("/"))
        if not os.path.exists(target):
            dead.append((f, l))

print("=== 页面清单 ===")
for r in report:
    flags = "".join([
        "Q" if r["quiz"] else "-",
        "M" if r["mark"] else "-",
        "P" if r["progress"] else "-",
    ])
    print(f'{r["page"]:16} {r["wordlike"]:>6}字 img{r["img"]:>3} link{r["links"]:>3} [{flags}] {r["h1"][:28]}')

print("\n=== 汇总 ===")
print("页面数:", len(report))
print("总字符:", sum(r["wordlike"] for r in report))
print("图片引用总数:", sum(r["img"] for r in report))
print("含测验页:", sum(1 for r in report if r["quiz"]))
print("含标记读完页:", sum(1 for r in report if r["mark"]))
print("死链数:", len(dead))
if dead:
    for d in dead[:15]:
        print("  死链:", d[0], "->", d[1])

bad_title = [r for r in report if r["title"].count("|") == 1 and r["title"].startswith("AI 通关手册")]
print("标题异常(可能只剩站名):", len(bad_title))
for b in bad_title:
    print("  ", b["page"], "|", b["title"])
