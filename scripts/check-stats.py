#!/usr/bin/env python3
"""校验正文里"写死的结构数"是否与实际一致。
会变的数据（章数/Lab 数/题数）一旦写死，就必须能被校验出来。"""
import re, glob, os, json, sys

DOCS = os.path.join(os.path.dirname(__file__), '..', 'docs')
chapters = sorted(glob.glob(os.path.join(DOCS, 'ch[0-9][0-9].md')))
n_files = len(chapters)                    # 13
n_body = len([c for c in chapters if 'ch00' not in c])   # 12（正文，不含第 0 章）
n_lab = sum(len(re.findall(r'(?m)^## Lab ', open(c, encoding='utf-8').read())) for c in chapters)
quiz = json.load(open(os.path.join(DOCS, '.vitepress/theme/data/quiz.json'), encoding='utf-8'))
n_quiz = sum(len(v.get('questions', v)) if isinstance(v, dict) else len(v) for v in quiz.values()) if isinstance(quiz, dict) else len(quiz)

# 只校验"总量"表述，避免误伤"每章 3 道题""做完 4 个 Lab"这类局部说法
RULES = [
    (r'(?:共|全书|总共|一共)\s*(\d+)\s*个 ?Lab', n_lab, 'Lab 总数'),
    (r'(?:共|全书|总共|一共)\s*(\d+)\s*道(?:题|测验)', n_quiz, '题目总数'),
    (r'(\d+) 个 ?Lab 全', n_lab, 'Lab 总数'),
]

# 代码块口径：text/无标注算"文字示意图"，其余算"真代码和命令"
# ch00 用它来解释"灰方块不用怕"，数字会随章节改动变化，必须校验
FENCE = chr(96) * 3
TEXTISH = ('', 'text', 'plain', 'txt', 'markdown', 'md', 'diff')
n_blocks = n_diagram = n_real = 0
for c in chapters:
    inb = False
    for line in open(c, encoding='utf-8').read().split('\n'):
        st = line.strip()
        if st.startswith(FENCE):
            if not inb:
                lang = st[3:].strip().lower()
                n_blocks += 1
                if lang in TEXTISH:
                    n_diagram += 1
                else:
                    n_real += 1
            inb = not inb

RULES += [
    (r'全书 \*\*(\d+) 个代码块\*\*', n_blocks, '代码块总数'),
    (r'\*\*(\d+) 个其实是文字示意图\*\*', n_diagram, '文字示意图数'),
    (r'真正的代码和命令只有 \*\*(\d+) 个\*\*', n_real, '真代码数'),
]

bad = []
for path in glob.glob(os.path.join(DOCS, '*.md')):
    name = os.path.basename(path)
    if name.startswith('changelog'):
        continue
    text = open(path, encoding='utf-8').read()
    for pat, want, label in RULES:
        for m in re.finditer(pat, text):
            got = int(m.group(1))
            if got != want:
                line = text[:m.start()].count('\n') + 1
                bad.append(f'{name}:{line}  {label}写作 {got}，实际 {want}')

print(f'实际：{n_files} 个章节文件（正文 {n_body} + 第0章）/ {n_lab} 个 Lab / {n_quiz} 道测验')
print(f'      {n_blocks} 个代码块（文字示意图 {n_diagram} / 真代码 {n_real}）')
if bad:
    print('\n不一致：')
    for b in bad: print('  ' + b)
    sys.exit(1)
print('正文里的结构数断言全部一致 ✓')
