#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""一键检查（跨平台版，取代只能在 Linux/git-bash 里跑的 check-all.sh）。

原 check-all.sh 硬依赖 bash + python3，在 Windows 上跑不起来：
  - Windows 没有 python3 这个名字，只有 python
  - PowerShell 默认禁跑 .ps1
所以改写成纯 Python，Windows / macOS / Linux 都能跑。

用法： python scripts/check-all.py
七项全 PASS 退出码 0，否则 1。
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
os.chdir(ROOT)

PY = sys.executable
rows = []
fail = 0


def run(args):
    p = subprocess.run(args, capture_output=True, text=True,
                       encoding='utf-8', errors='replace')
    return p.returncode, (p.stdout or '') + (p.stderr or '')


def py(script, *extra):
    return run([PY, os.path.join('scripts', script), *extra])


# 1. 结构完整性
code, out = py('check.py')
if '所有章节结构完整' in out:
    m = re.search(r'汉字合计: ([\d,]+)', out)
    rows.append(('结构', 'PASS', '%s 汉字' % (m.group(1) if m else '?')))
else:
    rows.append(('结构', 'FAIL', '见 python scripts/check.py'))
    fail = 1

# 2. 一致性
code, out = py('consistency.py')
if '未发现一致性问题' in out:
    rows.append(('一致性', 'PASS', ''))
else:
    rows.append(('一致性', 'FAIL', ''))
    fail = 1

# 3. 数据口径（章数 / Lab / 题数 / 代码块，正文写死就得对上）
code, out = py('check-stats.py')
if code == 0 and '全部一致' in out:
    d = re.search(r'实际：(.+)', out)
    b = re.search(r'(\d+ 个代码块（.+)', out)
    rows.append(('数据口径', 'PASS', (d.group(1) if d else '').strip()))
    if b:
        rows.append(('', '', b.group(1).strip()))
else:
    rows.append(('数据口径', 'FAIL', out.strip().replace('\n', ' | ')[:160]))
    fail = 1

# 4. 语言标注
code, out = py('validate-lang.py')
m = re.search(r'疑似标错（标成 text 但能解析成代码）：(\d+)', out)
n = int(m.group(1)) if m else 0
rows.append(('语言标注', 'PASS' if n == 0 else 'FAIL', '' if n == 0 else '%d 处标错' % n))
if n:
    fail = 1

# 5. 元数据（章节时长 / 字数）
code, out = py('update-meta.py', '--check')
if '全部一致' in out:
    rows.append(('元数据', 'PASS', ''))
else:
    py('update-meta.py')
    rows.append(('元数据', 'FIXED', '已自动重新生成 chapter-meta.json'))

# 6. 构建
npx = 'npx.cmd' if os.name == 'nt' else 'npx'
code, out = run([npx, 'vitepress', 'build', 'docs'])
m = re.search(r'build complete in [\d.]+s', out)
if code == 0 and m:
    rows.append(('构建', 'PASS', m.group(0)))
else:
    err = next((l for l in out.splitlines() if 'rror' in l), '构建失败')
    rows.append(('构建', 'FAIL', err[:160]))
    fail = 1

# 7. 产物体检
code, out = py('site-check.py')
m = re.search(r'死链数: (\d+)', out)
dead = int(m.group(1)) if m else -1
p = re.search(r'页面数: (\d+)', out)
pages = p.group(1) if p else '?'
if dead == 0:
    rows.append(('产物', 'PASS', '%s 页 / 死链 0' % pages))
else:
    rows.append(('产物', 'FAIL', '死链 %d' % dead))
    fail = 1

# 8. 脚本合规（Lab 六要素 / 画饼 / 产出卡 / 复制按钮）
code, out = py('compliance.py')
if '全部通过' in out:
    rows.append(('脚本合规', 'PASS', ''))
else:
    bad = len([l for l in out.splitlines() if re.match(r'\s+- ', l)])
    rows.append(('脚本合规', 'FAIL', '不合规 %d 条，见 scripts/compliance-report.json' % bad))
    fail = 1

print()
for name, status, extra in rows:
    print('%-10s %-6s %s' % (name, status, extra))
print()
print('==> 全部通过' if fail == 0 else '==> 有失败项')
sys.exit(fail)
