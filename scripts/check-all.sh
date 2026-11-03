#!/usr/bin/env bash
# 一键检查：跑完四项检查，只输出 PASS/FAIL + 关键数字（省 token）
set -uo pipefail
cd "$(dirname "$0")/.."

fail=0
out=""

# 1. 结构完整性
r=$(python3 scripts/check.py 2>&1)
if echo "$r" | grep -q "所有章节结构完整"; then
  total=$(echo "$r" | grep -o '汉字合计: [0-9,]*' | head -1)
  out+="结构    PASS  ${total}\n"
else
  out+="结构    FAIL  $(echo "$r" | grep -A3 '结构缺项' | head -2 | tr '\n' ' ')\n"; fail=1
fi

# 2. 一致性
r=$(python3 scripts/consistency.py 2>&1)
echo "$r" | grep -q "未发现一致性问题" && out+="一致性  PASS\n" || { out+="一致性  FAIL\n"; fail=1; }

# 3. 代码块语言标注
r=$(python3 scripts/validate-lang.py 2>&1)
if python3 scripts/check-stats.py > /tmp/.stats.log 2>&1; then
  echo '数据口径 PASS  '$(grep 实际 /tmp/.stats.log)
else
  echo '数据口径 FAIL'; cat /tmp/.stats.log; fail=1
fi
n=$(echo "$r" | grep -o '疑似标错（标成 text 但能解析成代码）：[0-9]*' | grep -o '[0-9]*$')
[ "${n:-0}" = "0" ] && out+="语言标注 PASS\n" || { out+="语言标注 FAIL  $n 处标错\n"; fail=1; }

# 4. 元数据
if python3 scripts/update-meta.py --check 2>&1 | grep -q "全部一致"; then
  out+="元数据  PASS\n"
else
  python3 scripts/update-meta.py > /dev/null 2>&1
  out+="元数据  已自动修正\n"
fi

# 5. 构建
if npx vitepress build docs > /tmp/_build.log 2>&1; then
  t=$(grep -o 'build complete in [0-9.]*s' /tmp/_build.log | head -1)
  out+="构建    PASS  $t\n"
else
  out+="构建    FAIL  $(grep -m1 -E 'error|Error' /tmp/_build.log)\n"; fail=1
fi

# 6. 产物体检
r=$(python3 scripts/site-check.py 2>&1)
dead=$(echo "$r" | grep -o '死链数: [0-9]*' | grep -o '[0-9]*$')
pages=$(echo "$r" | grep -o '页面数: [0-9]*' | grep -o '[0-9]*$')
[ "${dead:-1}" = "0" ] && out+="产物    PASS  ${pages} 页 / 死链 0\n" || { out+="产物    FAIL  死链 $dead\n"; fail=1; }

echo -e "$out"
[ $fail -eq 0 ] && echo "==> 全部通过" || echo "==> 有失败项"
exit $fail
