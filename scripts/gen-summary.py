#!/usr/bin/env python3
"""从 13 章正文抽取每节的「一句话版本」，生成 docs/summary.md。
改正文后重跑即可，不要手改 summary.md。"""
import re, glob, os, html, unicodedata

DOCS = os.path.join(os.path.dirname(__file__), '..', 'docs')
OUT = os.path.join(DOCS, 'summary.md')

def chapter_title(s):
    m = re.search(r'(?m)^# (.+)$', s)
    return m.group(1).strip() if m else ''

lines = [
    '# 全书一句话速览',
    '',
    '> 这一页是从正文**自动抽取**的：每节只取那句「一句话版本」，共 123 句。',
    '>',
    '> **怎么用**：想先知道"这本书讲什么"、或者读完后复习，看这一页就够，约 40 分钟。',
    '> 想知道"为什么"，再点标题回正文。',
    '',
    '::: tip 生成方式',
    '本页从正文自动抽取，改正文后重新生成即可。',
    ':::',
    '',
]

total = 0
for f in sorted(glob.glob(os.path.join(DOCS, 'ch[0-9][0-9].md'))):
    s = open(f, encoding='utf-8').read()
    ctitle = chapter_title(s)
    parts = re.split(r'(?m)^(## .+)$', s)
    rows = []
    for i in range(1, len(parts), 2):
        head = parts[i]
        body = parts[i + 1]
        if not re.match(r'## \d', head):
            continue
        m = re.search(r'(?ms)^### 一句话版本\s*\n+(.+?)\n', body)
        if not m:
            continue
        sent = m.group(1).strip()
        sent = re.sub(r'\*\*', '', sent)
        sec_title = head[3:].strip()
        slug = os.path.basename(f).replace('.md', '')
        anchor = head[3:].strip().lower()
        # VitePress 的锚点规则：去掉标点，空格转 -
        # 与 VitePress 的 slugify 保持一致：
        # NFKD → 去组合符/控制符 → rSpecial 替换为 '-' → 合并/去首尾 '-' → 数字开头加 '_'
        aid = unicodedata.normalize('NFKD', anchor)
        aid = ''.join(c for c in aid if unicodedata.category(c) not in ('Mn', 'Cc'))
        aid = re.sub(r'[\s~`!@#$%^&*()\-_+=\[\]{}|\\;:"\'\u201c\u201d\u2018\u2019<>,.?/]+', '-', aid)
        aid = re.sub(r'-{2,}', '-', aid).strip('-')
        if re.match(r'\d', aid):
            aid = '_' + aid
        rows.append(f'- **[{sec_title}](/{slug}.html#{aid})** — {sent}')
        total += 1
    if rows:
        lines.append(f'## {ctitle}')
        lines.append('')
        lines.extend(rows)
        lines.append('')

lines.append('---')
lines.append('')
lines.append(f'共 **{total}** 节，每节一句。回到 [第 0 章](/ch00) 看完整学习地图。')

open(OUT, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print(f'生成 {OUT}，共 {total} 条')
