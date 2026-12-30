# AGENTS.md — 工作区铁律

> 原文件随工作区重置丢失，本版按用户历史指令与会话约定重建。
> 与用户新指令冲突时，以用户当次指令为准。

---

## 1. 读取纪律（省 token，硬性）

- **不全文重读** `docs/ch*.md`。先 `grep -n` 定位行号，再用 `read --offset/--limit` 只读命中片段，单次不超过 80 行。
- 禁止 `cat ch*.md`、禁止把一个章节整篇塞进上下文。需要通读时，写脚本在本地统计，只把数字和结论带回来。
- 不重发长日志、浏览器快照、完整 HTML、完整 JSON。只报：结论 + 关键数字 + 文件路径。
- 工具输出先落盘（`> /tmp/x.log 2>&1`），再用 `grep`/`wc`/`tail` 取需要的几行。
- 大 HTML / 大报文一律在本地用 python+bs4 或 grep 处理，模型上下文里只留摘要。

## 2. 回答纪律

- **先给方案或答案，再动手**。不要"我先看看"然后一串工具调用。
- 主动汇报，每次带数据：改了什么文件、多少行、多少字、通过没通过。
- 中文作答。结论在前，细节在后。能上表格就上表格。
- 不确定的地方标 `[待核对]`，不编造路径、不编造命令输出。

## 3. 站点铁律

- 线上地址：**https://ai-playbook-nfg.pages.dev**（Cloudflare Pages，**项目名 `ai-playbook`**，域名才是 ai-playbook-nfg）
- 每次改完必须本地构建通过再部署；部署后访问 sitemap 或首页确认 200，再报"完成"。
- 站点是静态 VitePress，**13 章 + changelog + 一句话速览页**。**总字数不写死**——以 `scripts/check.py` 的输出为准（会随内容变）。新增/删除章节要同步：侧边栏配置、首页章节清单表、学习进度计数（`X / 13`）、sitemap。
- 章节模板五件套不可省：开场故事 → 主体小节 → 行业观察 → 踩坑实录 → Lab。
- **字数不设上限，也不设下限**（用户 2026-10-30 明确纠正）。唯一标准：读者读懂、读透、有感悟、有趣味、能沉浸式阅读和实操。需要就写长，不需要就写短。原「3,500–8,500 字」是重建时我自己编的判断，不是用户要求，已作废。
- **知识必须是当前最新的**：写任何技术内容前先联网检索，来源不限国内外——官方文档、GitHub、YouTube、X/Twitter、Hacker News、arXiv、各家 AI 公司博客、社区帖子。事实标「实锤」并注明时效（如「截至 2026 年 X 月」），推测标「推测」。
- **每次改动必须在 `docs/changelog.md` 追加一条版本记录，再部署。** 格式：`## vX.Y · YYYY-MM-DD`，下面用无序列表写清改了什么、为什么改、影响哪些页面。漏写 = 未完成，不许报"完成"。
- 部署后必须跑 `python3 scripts/site-check.py`，确认死链 0、标题无重复、组件在位，再把数字报给用户。

## 3.5 活数据铁律（2026-11-03 用户明确要求）

> **只要是会变的数据，就不许写死在正文里。能算的算，算不了的集中管 + 标时效。**

| 数据类型 | 处理方式 | 当前实现 |
|---|---|---|
| 章节时长 / 字数 | **自动生成** | `update-meta.py` → `theme/data/chapter-meta.json`，组件统一读 |
| 章数 / Lab 数 / 题数 | **脚本校验**，不一致就报错 | `check-stats.py`（已接入 check-all 第七项） |
| 总字数 / 总时长 | **正文不写**，只由动态组件显示 | 首页进度条、日程表 |
| Star 数 / 价格 / 模型能力 | **集中写 + 标「截至 YYYY-MM」**，不许散落各处 | 各章开头时效声明 + ch12 附录 |
| 具体日期 | 不写「今天/本周」这类相对词 | — |

**反例**：把"18 分钟"抄在组件里、"552 分钟"抄进首页——同一数据存三份，改一处另两处就错。

## 4. 文件约定

| 路径 | 用途 |
|---|---|
| `docs/ch00.md` ~ `docs/ch12.md` | 正文章节 |
| `docs/changelog.md` | 更新日志，每次改动追加一条 |
| `docs/.vitepress/config.ts` | 导航、侧边栏、head meta、sitemap `[待核对]` |
| `docs/public/images/` | 头图与插图 |
| `PROJECT_MAP.md` | 项目地图，结构变化时同步更新 |
| `MEMORY.md` | 用户档案，只在用户明确告知新信息后追加 |

## 5. 安全与合规

- 第 8 章、第 11 章涉及逆向/渗透内容：只写原理、路径、在**自有或授权环境**中的实操，不提供针对具体第三方系统的攻击指令。
- 网站上任何"破解卡密""免杀"类内容必须标注：实锤 vs 推测，并写清法律边界。
- 不往站点里塞真实手机号、真实 API Key、真实身份证等个人信息。

## 6. 成本纪律（血的教训）

一次会话烧掉约 3000 万 token、机器人死机。原因排查结论：

- **图片**：单张截图进上下文约 1,100–1,600 token，几十张就是十几万，但这不是主因。
- **主因是上下文平方级膨胀**：每轮请求都重发全部历史。工具返回的浏览器快照/HTML/JSON 动辄数万 token，累积到 30–50 轮后，单轮输入就上百万。
- **2026-10-30 二次实测（更严重）**：连续做 11 个版本后，**单步烧掉约 1,300 万 token**。原因是 30 轮对话后，每轮输入已达几十万 token。**这说明"省图片"根本不够，真正的杠杆是"减少轮数"。**
- **对策**：
  0. **一章一会话**：每完成 1–2 章，更新 `/user/workspace/PROGRESS.md`，然后开新会话。新会话读 PROGRESS.md（约 5 千 token）即可接上，不读历史。**单章成本从 100 万降到 2 万。**
  1. 截图只在必须"看"的时候用，一次会话不超过 10 张，看完即弃。
  2. 浏览器交互优先用 snapshot + find 定位，不整页截图。
  3. 大输出落盘，上下文只留 `grep` 结果。
  4. 每完成一个阶段就 compact / 开新会话，把结论写进 `PROJECT_MAP.md` 或 `progress.md` 再走。
  5. 长任务写脚本本地跑，让模型只读"结果表格"。

## 7. 会话启动顺序

1. 读本文件（AGENTS.md）
2. **读 `/user/workspace/PROGRESS.md`**（章节重写进度、写作标准、下一章计划）
3. 读 `PROJECT_MAP.md` 的「章节清单」和「关键功能位置」两节（仅在需要结构信息时）
3. 读 `MEMORY.md` 的「当前目标」
4. 再按用户当次指令动手

## 8. 环境坑（2026-10-29 实测）

**坑 1：`pids.max = 192`，Chromium 一个进程吃 124 个线程。**

症状：`vitepress build` 报
```
runtime: failed to create new OS thread (have 19 already; errno=11)
fatal error: newosproc
[vite:esbuild] The service was stopped
```
看起来像 esbuild 坏了，其实是 **cgroup 线程数打到上限**，esbuild 的 Go runtime 开不出新线程。

排查：
```bash
cat /sys/fs/cgroup/pids.current /sys/fs/cgroup/pids.max
ps -eLf --no-headers | wc -l
```

对策：**构建前先关浏览器**。`browser_close` 之后 pids 从 150 掉到 26，构建 7.35s 通过。别在开着 Chromium 时做构建。

**坑 2：`/user` 只有 974M，而且有 650M 被"已删除但仍被进程持有"的文件占着。**

```bash
df -h /user          # 974M 总 / 剩 180M
du -sh /user         # 只算出 129M，差额是 deleted 文件
ls -l /proc/*/fd | grep -c deleted   # 24 个
```

对策：构建前清 `docs/.vitepress/cache`，别囤 zip 和截图。磁盘只剩 180M 时构建仍有风险。

**坑 3：`pkill -f 'vitepress build'` 会把自己杀掉**，因为命令行本身含这个字符串。改成按 PID 精确 kill。

**坑 4：npm 装依赖时 esbuild 的 postinstall 被拦**

```bash
node node_modules/esbuild/install.js   # 手动补装二进制
```

**坑 5.5：Vue 组件漏 `<template>` 包裹 → 报 `SyntaxError: Invalid end tag`**

症状：构建报
```
SyntaxError: [plugin vite:vue] xxx.vue (100:5): Invalid end tag.
```
报错位置指向模板里的 `</div>`，但那段标签明明是对的。

真因：`<script setup>` 之后**直接写 HTML**，没包 `<template>`。SFC 解析器把这块当"自定义块"，不是模板，所以每个结束标签都"无效"。

排查：`node -e "const{parse}=require('@vue/compiler-sfc'); ..."` 看 `descriptor.template` 是否为 null。是 null 就是缺 `<template>`。

**坑 6：`pkill -f` 会杀掉自己（老坑，又踩了一次）**

`pkill -f 'vitepress preview'` 的命令行本身含这个字符串，shell 自己也被 SIGTERM。表现是命令输出 `[killed by signal: SIGTERM]`，后续步骤全没执行（2026-10-30 因此丢了一次 changelog 写入）。

对策：`ps -eo pid,cmd | grep -F 'xxx' | grep -v grep` 拿到 PID，再 `kill <PID>`；或者用 `pgrep -f` 取 PID 列表后精确杀。

**坑 7：代码块内部出现三反引号，会截断围栏**

症状：某些行的 `# 注释` 被当成一级标题，`consistency.py` 报「H1 数量异常」；页面渲染也可能错乱。

真因：Markdown 代码块里写了 ```（比如模板里说"不要加 json 围栏"）。这会提前闭合当前代码块，把后面的注释暴露成正文。

对策：**代码块内永远不要出现三个连续反引号**，改用文字描述（"json 围栏""代码块标记"）。排查命令：

```bash
grep -n '"```"' docs/ch*.md
```

**坑 5：项目名 ≠ 域名**

`ai-playbook`（项目）→ `ai-playbook-nfg.pages.dev`（域名）。部署命令必须用项目名。

---

## 9. Windows 环境坑（v4.65 · 2026-11-12 实测，接手时踩的）

> 第 8 节全部是 Linux 时代的坑，仍然有效。项目搬到 Windows 后新增 8 个，**不写下来每个新 AI 都会重踩一遍**。

**W1 没有 `python3`，只有 `python`。**
所有老文档写 `python3 scripts/xxx.py` 在这台机器上全失败。统一用 `python`。
`check-all.sh` / `deploy.sh` 已内部自动探测，找不到 `python3` 回落 `python`。

**W2 没有 bash。**
`C:\Windows\System32\bash.exe` 是 WSL 壳子但未装发行版；Git Bash 也没装。
→ `.sh` 在这台机器跑不了。**真逻辑已迁到 `.py`**：`check-all.sh` 只剩三行调用 `check-all.py`。

**W3 系统禁止执行 `.ps1`。**
报 `UnauthorizedAccess: 因为在此系统上禁止运行脚本`。`Set-ExecutionPolicy` 需管理员。
→ 别写 PowerShell 脚本，写 Python。

**W4 脚本写死 `/user/workspace/ai-playbook/...` 换机器就 `FileNotFoundError`。**
v4.65 修了 4 个（`site-check.py` / `deep-check.py` / `gen-feed.py` / `fill-quiz-answers.py`）。
**新增脚本一律 `os.path.dirname(os.path.abspath(__file__))`，禁止绝对路径。**

**W5 PowerShell 里 `npm` 解析成 `npm.ps1` 被策略拦。**
用 `npm.cmd` / `npx.cmd` 全路径，例如 `& "C:\Program Files\nodejs\npx.cmd"`。

**W6 Git 报 `LF will be replaced by CRLF`。** 无害，忽略。

**W7 PowerShell 输出中文乱码 / Python 报 `UnicodeEncodeError: gbk`。**
每条命令前 `chcp 65001 | Out-Null`，并设 `$env:PYTHONUTF8=1`、`$env:PYTHONIOENCODING="utf-8"`。

**W8 `curl.exe` 打 pages.dev 会超时。**
用 `Invoke-WebRequest -TimeoutSec 40`，或 `python scripts/verify-live.py`（已封装重试）。

---

## 10. 踩坑增补：坑 7 真的发生了（v4.65）

**2026-11-12，ch02 第 219 行代码块里出现三反引号，吞掉后面约 200 行正文**（2.1–2.2 整段），线上渲染成一整块灰字。

坑 7 原记录只说「会让某些行的 `# 注释` 被当成 H1」。**实际情况更严重：整段正文消失。**

`consistency.py` 和 `compliance.py` 都没报出来 —— 前者只查 H1 数量（这次没有多余的 H1），后者用成对解析避开了它。**这说明现有 7 项检查对这种渲染损坏是盲的。**

排查用这段（对每个 md 跑一遍，`state` 必须为 0）：

```python
F = chr(96) * 3
state = 0
for i, l in enumerate(open(path, encoding="utf-8").read().split("\n"), 1):
    st = l.strip()
    if st.startswith(F):
        if state == 0:
            state, start = 1, i
        else:
            if st != F:
                print("坏闭合", i, st[:30])
            state = 0
    elif F in l:
        print("行内三反引号", i, st[:60])
print("state =", state)   # 必须 0
```

---

## 11. 活数据校验增补（v4.65）

`check-stats.py` 原来只管章数 / Lab / 题数。**ch00 那段"479 个代码块 / 337 个示意图 / 142 个真代码"没有任何校验器管，已经过期了一整轮**（写着 516/339/140）。

v4.65 新增 3 条规则，直接对着 ch00 那三行文字校验：
- `全书 **N 个代码块**`
- `**N 个其实是文字示意图**`
- `真正的代码和命令只有 **N 个**`

**规则**：以后凡是要在正文里写死一类数字，就同时给 `check-stats.py` 加一条规则。**没有校验的硬编码 = 定时炸弹。**

---

## 12. 部署坑增补（v4.65）

**`--commit-dirty=true` 会把未提交的工作区内容一起传上线。**

2026-11-03 那次用 v4.63 部署，工作区里躺着还没提交的 `data-sources.md`，结果页面上了线、changelog 却停在 v4.63 —— 造成「页面在、版本里没它」的错位，一个月后才发现。

**对策**：部署前先 `git status` 看清楚；**如果部署后才写 changelog，必须再部署一次**，否则线上和版本号对不上。

---

## 13. token 校验的正确判据（v4.65）

本项目用的是 **Account API Token，scope 只有 `Account.Cloudflare Pages:Edit`**。

这种 scoped token 访问 `/user`、`/accounts`、`/memberships` **一律 403**，那是正常的，**别误判成 token 失效**。

唯一可靠判据：

```
GET /accounts/a1bdc33c0c57d26fb2c612f924a1f486/pages/projects
```

能看到 `ai-playbook` 就说明能部署。已封装为 `python scripts/check-token.py`。

另：该端点**不接受 `per_page` 参数**，传了报 `8000024 Invalid list options`。
