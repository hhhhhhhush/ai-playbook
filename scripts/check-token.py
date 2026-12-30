#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""校验 Cloudflare API Token 是否有效、能不能部署本项目的 Pages。

设计说明（v4.65）：
本项目用的是 **Account API Token，scope 只有 Cloudflare Pages**。
这种 scoped token 对 /user、/accounts、/memberships 一律返回 403，
那是正常的 —— 别拿它当"token 失效"。
唯一可靠的判据是：能不能列出 /accounts/{id}/pages/projects 并看到 ai-playbook。

另：/pages/projects 不接受 per_page 参数（传了报 8000024 Invalid list options），
所以不要加任何 query string。

用法： python scripts/check-token.py
"""
import json
import os
import sys
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
API = 'https://api.cloudflare.com/client/v4'
ACCOUNT_ID = os.environ.get('CLOUDFLARE_ACCOUNT_ID', 'a1bdc33c0c57d26fb2c612f924a1f486')
PROJECT = 'ai-playbook'
DOMAIN = 'ai-playbook-nfg.pages.dev'


def read_token():
    t = os.environ.get('CLOUDFLARE_API_TOKEN')
    if t:
        return t.strip()
    p = os.path.join(ROOT, '.cf_token')
    if os.path.exists(p):
        return open(p, encoding='utf-8').read().strip()
    print('缺少 .cf_token，也没设 CLOUDFLARE_API_TOKEN')
    sys.exit(1)


def call(path, tok):
    req = urllib.request.Request(API + path,
                                 headers={'Authorization': 'Bearer ' + tok,
                                          'User-Agent': 'ai-playbook-check'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, json.loads(r.read().decode('utf-8', 'replace'))
    except urllib.error.HTTPError as e:
        body = e.read().decode('utf-8', 'replace')
        try:
            return e.code, json.loads(body)
        except Exception:
            return e.code, {'raw': body[:200]}
    except Exception as e:
        return 0, {'err': str(e)}


tok = read_token()
print('token   %s…%s  （%d 字符）' % (tok[:8], tok[-4:], len(tok)))
print('account %s' % ACCOUNT_ID)
fail = 0

# 1. token 有效性
st, d = call('/user/tokens/verify', tok)
active = bool(d.get('success')) and (d.get('result') or {}).get('status') == 'active'
print('1. token 有效    %s' % ('PASS' if active else 'FAIL  %s' % (d.get('errors') or d.get('err'))))
if not active:
    fail = 1

# 2. Pages 项目可见性（这才是真正决定能不能部署的判据）
st, d = call('/accounts/%s/pages/projects' % ACCOUNT_ID, tok)
projs = d.get('result') or []
target = next((p for p in projs if p.get('name') == PROJECT), None)
print('2. Pages 权限    %s' % ('PASS' if target else 'FAIL'))
for p in projs:
    sub = p.get('subdomain') or '?'
    print('     %-24s %s%s' % (p.get('name'), sub,
                               '   ← 目标' if p.get('name') == PROJECT else ''))
if not target:
    print('     %s' % (d.get('errors') or d.get('err') or d.get('raw')))
    fail = 1

# 3. 生产环境最近一次部署
if target:
    st, d = call('/accounts/%s/pages/projects/%s/deployments' % (ACCOUNT_ID, PROJECT), tok)
    deps = (d.get('result') or [])
    if deps:
        latest = deps[0]
        stage = (latest.get('latest_stage') or {})
        print('3. 最近部署      %s  %s  [%s]' % (
            latest.get('created_on', '?')[:19],
            latest.get('short_id') or latest.get('id', '')[:8],
            stage.get('name', '?')))
    else:
        print('3. 最近部署      无记录 / 无权限')

print()
if fail == 0:
    print('==> 可以部署（项目 %s → %s）' % (PROJECT, DOMAIN))
else:
    print('==> 有问题，见上')
sys.exit(fail)
