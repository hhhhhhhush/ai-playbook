#!/usr/bin/env bash
# 部署到 Cloudflare Pages
# 项目名 ai-playbook，域名 ai-playbook-nfg.pages.dev（两者不同名，别改）
# 用法：CLOUDFLARE_API_TOKEN=xxx ./scripts/deploy.sh
set -euo pipefail

cd "$(dirname "$0")/.."

PROJECT="ai-playbook"
ACCOUNT_ID="${CLOUDFLARE_ACCOUNT_ID:-a1bdc33c0c57d26fb2c612f924a1f486}"
BRANCH="${BRANCH:-main}"
DOMAIN="ai-playbook-nfg.pages.dev"

if [ -z "${CLOUDFLARE_API_TOKEN:-}" ]; then
  echo "缺少 CLOUDFLARE_API_TOKEN" >&2
  exit 1
fi
export CLOUDFLARE_API_TOKEN CLOUDFLARE_ACCOUNT_ID="$ACCOUNT_ID"

echo "==> 1/4 生成 RSS"
python3 scripts/gen-feed.py

echo "==> 2/4 构建"
npm run docs:build

echo "==> 3/4 校验产物"
test -f docs/.vitepress/dist/index.html || { echo "构建产物缺失" >&2; exit 1; }
test -f docs/.vitepress/dist/sitemap.xml || { echo "sitemap 缺失" >&2; exit 1; }
test -f docs/.vitepress/dist/feed.xml || { echo "feed.xml 缺失" >&2; exit 1; }
PAGES=$(find docs/.vitepress/dist -name '*.html' | wc -l)
SIZE=$(du -sh docs/.vitepress/dist | cut -f1)
echo "    HTML 页面: ${PAGES} | 产物大小: ${SIZE}"

echo "==> 4/4 上传到 Cloudflare Pages（项目 ${PROJECT}）"
npx --yes wrangler@3 pages deploy docs/.vitepress/dist \
  --project-name="$PROJECT" \
  --branch="$BRANCH" \
  --commit-dirty=true

echo "==> 完成：https://${DOMAIN}"
