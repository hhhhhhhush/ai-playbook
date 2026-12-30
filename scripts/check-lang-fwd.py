# -*- coding: utf-8 -*-
"""校验代码块语言标注的**双向**问题（补 validate-lang.py 的盲区）：

validate-lang.py 只查「标成 text 但其实是代码」。
它漏了反向：「标成 python 但根本不是 Python」——这种块在页面上会带着
错误的高亮和错误的复制语义，读者复制去跑必然报错。

v4.65 实测发现 2 处：
  ch06 L2086  Colab 的 ! 命令，标成了 python
  ch10 L1560  裸 except 片段，标成了 python

用法： python scripts/check-lang-fwd.py
"""
import ast
import glob
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.abspath(os.path.join(HERE, '..', 'docs'))
F = chr(96) * 3

PY_LANGS = ('python', 'py', 'python3')

problems = []
stats = {'blocks': 0, 'py': 0, 'py_ok': 0, 'py_fail': 0}

for path in sorted(glob.glob(os.path.join(DOCS, '*.md'))):
    name = os.path.basename(path)
    lines = open(path, encoding='utf-8').read().split('\n')
    inb = False
    lang = ''
    start = 0
    buf = []
    for i, l in enumerate(lines, 1):
        st = l.strip()
        if st.startswith(F):
            if not inb:
                lang = st[3:].strip().lower()
                start = i
                buf = []
                inb = True
                stats['blocks'] += 1
            else:
                if lang in PY_LANGS:
                    stats['py'] += 1
                    code = '\n'.join(buf).strip()
                    if code:
                        try:
                            ast.parse(code)
                            stats['py_ok'] += 1
                        except SyntaxError as e:
                            stats['py_fail'] += 1
                            first = code.split('\n')[0][:60]
                            problems.append((name, start, e.msg, first))
                inb = False
            continue
        if inb:
            buf.append(l)

print('代码块 %d 个，其中标 python 的 %d 个（语法通过 %d / 失败 %d）'
      % (stats['blocks'], stats['py'], stats['py_ok'], stats['py_fail']))

if problems:
    print('\n=== 标成 python 但语法不合法（要么改语言标注，要么补全代码）===')
    for name, ln, msg, first in problems:
        print('  %-16s L%-5d %-42s 首行: %s' % (name, ln, msg[:42], first))
    sys.exit(1)
print('\n全部通过 ✓')
