import random
import re
import time
import urllib.error
import urllib.request

BASE = 'https://ai-playbook-nfg.pages.dev'


def get(path, tries=4):
    last = None
    for _ in range(tries):
        url = BASE + path + ('&' if '?' in path else '?') + 'cb=%d' % random.randint(1, 999999)
        req = urllib.request.Request(url, headers={'Cache-Control': 'no-cache',
                                                   'User-Agent': 'Mozilla/5.0'})
        try:
            with urllib.request.urlopen(req, timeout=45) as r:
                return r.status, r.read().decode('utf-8', 'replace')
        except urllib.error.HTTPError as e:
            return e.code, ''
        except Exception as e:
            last = e
            time.sleep(2)
    return 0, str(last)


CHECKS = [
    ('/', ['AI 通关手册']),
    ('/ch00', ['学习地图']),
    ('/ch02', ['机器学习', '特征工程']),          # 修 bug 那章：确认 2.1–2.2 正文回来了
    ('/changelog', ['v4.69', 'v4.68']),
    ('/data-sources', ['复核周期']),
    ('/summary', ['一句话']),
    ('/sitemap.xml', ['<urlset']),
    ('/feed.xml', ['<rss']),
]

fail = 0
for path, keys in CHECKS:
    st, body = get(path)
    miss = [k for k in keys if k not in body]
    ok = st == 200 and not miss
    print('%-16s %s  %4d  len=%-7d %s' % (path, 'PASS' if ok else 'FAIL', st, len(body),
                                          '' if ok else '缺 ' + ','.join(miss)))
    if not ok:
        fail = 1

# ch02 那段曾被吞掉的正文，单独确认
st, body = get('/ch02')
if '免费软件推荐' in body:
    i = body.find('免费软件推荐')
    seg = body[i:i + 400]
    outside_code = '</code></pre>' in seg or '<p>' in seg
    print('ch02 代码块闭合      %s' % ('PASS' if outside_code else 'FAIL'))
    if not outside_code:
        fail = 1
else:
    print('ch02 代码块闭合      FAIL  找不到关键字')
    fail = 1

print()
print('==> 线上验证全部通过' if fail == 0 else '==> 线上验证有问题')
