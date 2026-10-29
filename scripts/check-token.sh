#!/usr/bin/env bash
# 检查 Cloudflare API Token 是否有效、有没有 Pages 权限
# 用法：CLOUDFLARE_API_TOKEN=xxx ./scripts/check-token.sh
set -uo pipefail

TOKEN="${CLOUDFLARE_API_TOKEN:?需要 CLOUDFLARE_API_TOKEN}"
API="https://api.cloudflare.com/client/v4"
H="Authorization: Bearer ${TOKEN}"

echo "== 1. token 本身是否有效 =="
curl -s "$API/user/tokens/verify" -H "$H" | python3 -c "import sys,json;d=json.load(sys.stdin);print('success=',d.get('success'),'status=',d.get('result',{}).get('status'),'msg=',d.get('messages'))" 2>/dev/null || echo "解析失败"

echo "== 2. 能访问哪些账号 =="
curl -s "$API/accounts?per_page=50" -H "$H" | python3 -c "
import sys,json
d=json.load(sys.stdin)
if not d.get('success'):
    print('FAIL', d.get('errors')); sys.exit()
for a in d.get('result',[]):
    print(a['id'], '|', a['name'])
" 2>/dev/null || echo "解析失败"

echo "== 3. Pages 项目列表 =="
for ACC in $(curl -s "$API/accounts?per_page=50" -H "$H" | python3 -c "
import sys,json
d=json.load(sys.stdin)
for a in d.get('result',[]): print(a['id'])
" 2>/dev/null); do
  echo "-- account $ACC"
  curl -s "$API/accounts/$ACC/pages/projects?per_page=50" -H "$H" | python3 -c "
import sys,json
d=json.load(sys.stdin)
if not d.get('success'):
    print('   FAIL', str(d.get('errors'))[:200]); sys.exit()
for p in d.get('result',[]):
    print('   ', p['name'], '|', p.get('subdomain'), '|', (p.get('domains') or []))
" 2>/dev/null
done
