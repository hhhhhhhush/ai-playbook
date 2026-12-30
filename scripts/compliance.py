#!/usr/bin/env python3
"""compliance.py — 对照 CONSTITUTION.md 15 条规则做合规检查
只检查可自动化的部分；主观项（幽默感、类比质量）标注为需人工。
"""
import os, re, glob, json
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
DIST = os.path.join(DOCS, ".vitepress", "dist")

files = sorted(glob.glob(os.path.join(DOCS, "ch[0-9][0-9].md")))
report = defaultdict(list)
stats = defaultdict(int)

# ---------- 规则 7：Lab 六要素 ----------
# 注：书里 Lab 有两种合法版式——
#   A 单线版：**难度**：⭐⭐☆☆☆　**预计耗时**：30 分钟
#   B 三档门版：**门槛**：🟢 门①零安装 … 🟡 门② … 🔴 门③（耗时写在 门① 小标题里）
# 两种都要能识别，否则 B 版式会被误判成"缺要素"。
LAB_PARTS = {
    "难度星级": r"难度|★★|★{1,5}|门槛|门①",
    "预计耗时": r"预计耗时|耗时|大约\s*\d+\s*分钟|用时|（\d+\s*分钟|\d+\s*分钟）",
    "目标": r"目标[*\s]*[:：]|\*\*目标\*\*|你会得到|你能拿到|完成后",
    "分步操作": r"步骤|第一步|1\.\s|第 1 步|门①",
    "验收标准": r"验收|检查点|你怎么知道.*成功|通过标准",
    "卡住了": r"卡住|遇到问题|排错|如果失败|卡在",
}

for path in files:
    name = os.path.basename(path)
    text = open(path, encoding="utf-8").read()
    # 切出所有 Lab 区块
    blocks = re.split(r"^##+\s*(Lab\s*\d+-\d+.*)$", text, flags=re.M)
    # blocks: [前言, 标题1, 内容1, 标题2, 内容2, ...]
    for i in range(1, len(blocks), 2):
        title = blocks[i].strip()
        body = blocks[i + 1] if i + 1 < len(blocks) else ""
        # 到下一个同级标题为止
        body = re.split(r"^##\s", body, flags=re.M)[0]
        stats["labs"] += 1
        missing = []
        for part, pat in LAB_PARTS.items():
            if not re.search(pat, body):
                missing.append(part)
        if missing:
            report["规则7 Lab 缺要素"].append(f"{name} · {title}：缺 {'、'.join(missing)}")

# ---------- 规则 8：代码块语言标注 ----------
for path in files:
    name = os.path.basename(path)
    text = open(path, encoding="utf-8").read()
    # 成对解析代码块，避免把结束标记 ``` 当成"未标语言"
    fences = []
    in_block = False
    for line in text.split("\n"):
        st = line.strip()
        if st.startswith("```"):
            if not in_block:
                fences.append(st[3:].strip())
                in_block = True
            else:
                in_block = False
    total = len(fences)
    naked = sum(1 for f in fences if not f)
    stats["code_blocks"] += total
    stats["code_no_lang"] += naked
    if naked:
        report["规则8 代码块未标语言"].append(f"{name}：{naked}/{total} 个代码块没标语言")

# ---------- 规则 4：营销腔 ----------
# 「必看」本身是"必须阅读"的正常表达，不算营销腔，已移出
BANNED = ["震惊", "错过后悔", "后悔一辈子", "惊呆", "炸裂", "封神",
          "月入十万", "三天速成", "稳赚", "躺赚", "零门槛暴富"]

# 上下文出现这些词，说明是在引用/批判营销话术，属于规则 5 要求的反例
NEGATION = ["不", "别", "骗", "崩", "假", "话术", "真相", "警惕", "跑路", "拒绝",
            "风险", "坑", "没有", "避免", "一律不信", "警示", "骗局", "传销", "反面"]
for path in files:
    name = os.path.basename(path)
    text = open(path, encoding="utf-8").read()
    for w in BANNED:
        for m in re.finditer(re.escape(w), text):
            i = m.start()
            ctx = text[max(0, i - 40):i + 40]
            if any(neg in ctx for neg in NEGATION):
                continue  # 引用/批判语境，合法
            # 被引号包裹 = 引用他人话术，合法
            prev_ch = text[i - 1] if i > 0 else ""
            next_ch = text[i + len(w)] if i + len(w) < len(text) else ""
            if prev_ch in '""''「' or next_ch in '""''」':
                continue
            # 同一段落内被引号包住 = 引用现象（如短视频标题）
            if '"' in ctx or '"' in ctx or '「' in ctx:
                continue
            report["规则4 营销腔词汇"].append(f"{name}：出现「{w}」于非否定语境：…{ctx.strip()[:40]}…")

# ---------- 规则 14：本章产出卡 ----------
for path in files:
    name = os.path.basename(path)
    text = open(path, encoding="utf-8").read()
    if name == "ch12.md":
        continue  # 附录不适用
    if not re.search(r"本章产出|你会得到|学完这章", text):
        report["规则14 缺本章产出"].append(name)
    else:
        stats["has_output"] += 1

# ---------- 规则 6：不画饼（承诺性表述）----------
# 只看"是不是在承诺"。以下都属合法，必须放过，否则脚本自己就成了假阳性制造机：
#   否定/反思语境（以为…就一定能）、引号内引用他人话术、技术陈述（理论上一定能破）
PROMISE = [
    r"保证.{0,6}学会",
    r"(?<!不)一定.{0,4}能",
    r"(?<![装安])包会",          # 排除"安装包会注册服务"
    r"学完.{0,8}月入",
]
SAFE_CTX = ["不", "别", "以为", "误", "坑", "错", "假", "话术", "骗", "警惕", "风险",
            "理论", "原理", "前提", "假设", "如果", "除非", "通常", "大多数", "未必",
            "没有人", "谁能", "没人"]
SAFE_QUOTE = ['"', '"', "「", "」", "『", "』", "《", "》"]


def _safe(text, m):
    line_start = text.rfind("\n", 0, m.start()) + 1
    line_end = text.find("\n", m.end())
    line = text[line_start: line_end if line_end != -1 else len(text)]
    if any(q in line for q in SAFE_QUOTE):
        return True
    lo = max(line_start, m.start() - 12)
    hi = min(line_end if line_end != -1 else len(text), m.end() + 12)
    window = text[lo:hi]
    return any(w in window for w in SAFE_CTX)


for path in files:
    name = os.path.basename(path)
    text = open(path, encoding="utf-8").read()
    for pat in PROMISE:
        for m in re.finditer(pat, text):
            if _safe(text, m):
                continue
            ln = text[: m.start()].count("\n") + 1
            report["规则6 疑似画饼"].append(f"{name}:{ln}：{m.group(0)}")

# ---------- 规则 13：代码一键复制（查构建产物）----------
if os.path.isdir(DIST):
    has_copy = False
    zh_copy = False
    for f in glob.glob(os.path.join(DIST, "assets", "*.js")) + \
             glob.glob(os.path.join(DIST, "assets", "chunks", "*.js")):
        try:
            s = open(f, encoding="utf-8", errors="ignore").read()
        except Exception:
            continue
        if "Copy code" in s or "复制代码" in s or "copied" in s.lower():
            has_copy = True
            if "复制代码" in s or "已复制" in s:
                zh_copy = True
            break
    stats["copy_button"] = has_copy
    stats["copy_button_zh"] = zh_copy
    if not has_copy:
        report["规则13 缺代码一键复制"].append("构建产物里未找到复制按钮相关代码")

# ---------- 规则 12：形态要素（查首页/章节页 HTML）----------
if os.path.isdir(DIST):
    ch = os.path.join(DIST, "ch01.html")
    if os.path.exists(ch):
        h = open(ch, encoding="utf-8").read()
        checks = {
            "左侧目录树": "VPSidebar" in h,
            "顶部搜索": "VPLocalSearch" in h or "DocSearch" in h,
            "上下章导航": "pager-link" in h,
            "右侧本页目录": "VPDocAsideOutline" in h,
        }
        for k, v in checks.items():
            if not v:
                report["规则12 形态缺项"].append(k)

print("=== 可自动化项统计 ===")
print(f"  章节文件            {len(files)}")
print(f"  Lab 总数            {stats['labs']}")
print(f"  代码块总数          {stats['code_blocks']}（未标语言 {stats['code_no_lang']}）")
print(f"  有「本章产出」的章  {stats['has_output']}/{len(files)}")
print(f"  代码复制按钮        {'有' if stats.get('copy_button') else '无'}"
      f"{'（中文）' if stats.get('copy_button_zh') else '' if stats.get('copy_button') else ''}")

print("\n=== 不合规项 ===")
if not report:
    print("  全部通过 ✓")
else:
    for kind, items in report.items():
        print(f"\n[{kind}] {len(items)} 条")
        for it in items[:12]:
            print("  -", it)
        if len(items) > 12:
            print(f"  … 另有 {len(items)-12} 条")

print("\n=== 需人工判断（脚本查不了）===")
print("  · 规则1 术语首次出现是否都解释了")
print("  · 规则3 每个概念是否讲清「是什么/为什么/怎么用/坑在哪」")
print("  · 规则4 幽默是否油腻、类比是否恰当")
print("  · 规则5 真实案例/反例/踩坑故事是否全书不重复")

out = os.path.join(ROOT, "scripts", "compliance-report.json")
json.dump({k: v for k, v in report.items()}, open(out, "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"\n报告已写入: {out}")
