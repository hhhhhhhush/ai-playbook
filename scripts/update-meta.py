#!/usr/bin/env python3
"""同步各章开头的「预计阅读 X 分钟 · 全文约 Y 字」元数据。

用法：python3 scripts/update-meta.py [--check]

口径：
- 字数 = 正文汉字数 + 英文单词数 + 代码块按行折算（约每行 8 字）
- 阅读速度 = 350 字/分钟（技术内容，边读边想）

--check 只报告不一致，不改文件（用于 CI / 部署前检查）。
"""
import re
import sys
import glob
import os
import json

DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
SPEED = 350          # 字/分钟
CODE_LINE = 8        # 每行代码折算的"字"

PAT_CN = re.compile(r'[\u4e00-\u9fa5]')
PAT_EN = re.compile(r'[a-zA-Z]+')


def count_words(text):
    """统计"阅读字数"：汉字 + 英文词 + 代码行折算。"""
    # 先把代码块抠出来单独算
    code_lines = 0
    body = []
    in_code = False
    for line in text.split('\n'):
        if line.startswith('```'):
            in_code = not in_code
            continue
        if in_code:
            if line.strip():
                code_lines += 1
        else:
            body.append(line)
    plain = '\n'.join(body)
    cn = len(PAT_CN.findall(plain))
    en = len(PAT_EN.findall(plain))
    return cn + en + code_lines * CODE_LINE


def main():
    check_only = '--check' in sys.argv
    files = sorted(glob.glob(os.path.join(DOCS, 'ch*.md')))
    files = [f for f in files if not f.endswith('changelog.md')]
    problems = []
    meta_out = {}
    for path in files:
        text = open(path, encoding='utf-8').read()
        n = count_words(text)
        minutes = max(1, round(n / SPEED))
        new_line = '预计阅读 **%d 分钟** · 全文约 %s 字' % (minutes, format(n, ','))
        m = re.search(r'预计阅读 \*\*\d+ 分钟\*\* · 全文约 [\d,]+ 字', text)
        name = os.path.basename(path)
        meta_out[name.replace('.md', '')] = {'min': minutes, 'words': n}
        if not m:
            # 没有元数据行，插在第一个标题后
            lines = text.split('\n')
            idx = next((i for i, l in enumerate(lines) if l.startswith('# ')), 0)
            if check_only:
                problems.append((name, '缺少元数据行', new_line))
                continue
            lines.insert(idx + 2, '')
            lines.insert(idx + 3, new_line)
            open(path, 'w', encoding='utf-8').write('\n'.join(lines))
            print('%-10s 已插入  %s' % (name, new_line))
            continue
        old_line = m.group()
        if old_line == new_line:
            print('%-10s 一致    %s' % (name, new_line))
        elif check_only:
            problems.append((name, old_line, new_line))
            print('%-10s 不一致  旧: %s' % (name, old_line))
            print('%-10s            新: %s' % ('', new_line))
        else:
            open(path, 'w', encoding='utf-8').write(text.replace(old_line, new_line, 1))
            print('%-10s 已更新  %s' % (name, new_line))

    # 供前端组件读取（避免各处硬编码章节时长）
    out_json = os.path.join(DOCS, '.vitepress', 'theme', 'data', 'chapter-meta.json')
    os.makedirs(os.path.dirname(out_json), exist_ok=True)
    with open(out_json, 'w', encoding='utf-8') as f:
        json.dump(meta_out, f, ensure_ascii=False, indent=2, sort_keys=True)
    print('\n已写出 %s（%d 章）' % (out_json, len(meta_out)))

    if check_only and problems:
        print('\n共 %d 处不一致。跑 python3 scripts/update-meta.py 修正。' % len(problems))
        sys.exit(1)
    if check_only:
        print('\n全部一致 ✓')


if __name__ == '__main__':
    main()
