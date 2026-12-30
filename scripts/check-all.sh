#!/usr/bin/env bash
# 一键检查。实现在 check-all.py（跨平台：Windows 没有 python3，也没有 bash）。
# 保留本文件只为兼容旧习惯：./scripts/check-all.sh 仍然能用。
set -uo pipefail
cd "$(dirname "$0")/.."

PY="python3"
command -v python3 > /dev/null 2>&1 || PY="python"
exec "$PY" scripts/check-all.py
