# HANDOFF.md — 会话交接文档

> 上一轮会话（2026-10-29）结束时的完整状态。新会话先读这个文件，再读 `AGENTS.md` 和 `ai-playbook/CONSTITUTION.md`，然后就能直接接着干，不用重新摸索。
> 读完后可以删掉本文件，或留在仓库里当项目状态快照。

---

## 0. 一分钟速览

| 项 | 值 |
|---|---|
| 项目 | 「AI 通关手册」13 章 AI 教程站 |
| 线上 | **https://ai-playbook-nfg.pages.dev** |
| 版本 | **v3.1**（2026-10-29） |
| 内容量 | 13 章，**75,173 汉字**，199 个代码块，12 个 Lab，36 道测验 |
| 本地 | `/user/workspace/ai-playbook`（已 git 化，7 次提交） |
| 部署 | Cloudflare Pages，**项目名 `ai-playbook`**（域名才是 ai-playbook-nfg） |
| 账号 | Account ID `a1bdc33c0c57d26fb2c612f924a1f486` |
| Token | 存在 `/user/workspace/ai-playbook/.cf_token`，**不进 git** |

**每次更新完必须把网址重新发一遍给用户。**

---

## 1. 用户是谁，怎么跟他说话

| 项 | 值 |
|---|---|
| 称呼 | **爸爸** |
| 风格 | **中立、不谄媚、有错直接指出来**。不要捧，不要绕，不要自我表扬 |
| 输入方式 | 语音输入，断句随意，不用迁就 |
| 在意什么 | 省钱（token）、改动要能回滚、别糊弄、别把"我之前的判断"说成"他说的" |
| 软肋（他自己写的） | 想挣钱、缺执行力和启动资金、爱"规划到完美才动手" |

**硬规矩：引用历史结论时必须标明是「用户说的」还是「我之前的判断」。** 上一轮我把自己的话当成他的话引用，被当场指出。

---

## 2. 三条必须遵守的文件

| 文件 | 作用 |
|---|---|
| `/user/workspace/AGENTS.md` | 工作区铁律：读取纪律、回答纪律、站点铁律、环境坑 |
| `ai-playbook/CONSTITUTION.md` | 写作与建站宪法 15 条（内容/实操/质量/网站四组） |
| `ai-playbook/PROJECT_MAP.md` | 项目地图：结构、章节清单、功能位置、部署命令、脚本清单 |

**改稿前必读 CONSTITUTION.md。违反七条质量红线的内容要打回重写。**

---

## 3. 目录结构

```
/user/workspace/
├── AGENTS.md                 工作区铁律
├── MEMORY.md                 用户档案
├── HANDOFF.md                本文件
├── ai-playbook/
│   ├── CONSTITUTION.md       写作宪法 15 条
│   ├── PROJECT_MAP.md        项目地图
│   ├── .cf_token             部署 token（git 忽略）
│   ├── package.json
│   ├── docs/
│   │   ├── ch00.md ~ ch12.md 正文（13 章）
│   │   ├── changelog.md      更新日志（v1.0 → v3.1）
│   │   ├── index.md          首页（hero + features + 进度面板 + 路径图）
│   │   ├── .vitepress/
│   │   │   ├── config.mts    导航/侧边栏/sitemap/head
│   │   │   └── theme/
│   │   │       ├── index.ts  主题入口（挂 6 个组件 + not-found 插槽）
│   │   │       ├── custom.css 全部自定义样式（含打印样式）
│   │   │       ├── data/quiz.json  36 道测验题 + 答案 + 解析
│   │   │       └── components/     ProgressTracker / PathPicker / ChapterQuiz / MarkRead / GlobalUI / NotFound
│   │   └── public/
│   │       ├── images/       19 张 SVG 插图 + headers/ 52 张头图
│   │       ├── favicon.ico, icon-192.png, icon-512.png, apple-touch-icon.png
│   │       ├── og-image.png, site.webmanifest, robots.txt, feed.xml
│   └── scripts/
│       ├── check.py          章节七件套完整性
│       ├── consistency.py    术语/引用/图片/Lab 编号一致性
│       ├── validate-lang.py  代码块语言标注自动校验
│       ├── compliance.py     对照宪法 15 条做合规检查
│       ├── site-check.py     构建产物体检（标题/图片/链接/组件）
│       ├── deep-check.py     深度静态检查（锚点/meta/代码块/表格）
│       ├── gen-feed.py       生成 RSS
│       ├── deploy.sh         一键部署（RSS→构建→校验→上传）
│       ├── auto-lang.py      代码块语言自动推断
│       └── fill-quiz-answers.py  写入测验答案
```

---

## 4. 部署（核心操作）

```bash
cd /user/workspace/ai-playbook

# 一条命令完成：生成 RSS → 构建 → 校验 → 上传
CLOUDFLARE_API_TOKEN=$(cat .cf_token) ./scripts/deploy.sh

# 或者分步
python3 scripts/gen-feed.py
python3 scripts/check.py && python3 scripts/consistency.py && python3 scripts/validate-lang.py && python3 scripts/compliance.py
npx vitepress build docs
CLOUDFLARE_API_TOKEN=$(cat .cf_token) CLOUDFLARE_ACCOUNT_ID=a1bdc33c0c57d26fb2c612f924a1f486 \
  npx --yes wrangler@3 pages deploy docs/.vitepress/dist --project-name=ai-playbook --branch=main --commit-dirty=true

# 提交
git add -A && git -c commit.gpgsign=false commit -m "..." 
```

**部署后必须验证线上**：

```bash
curl -sL "https://ai-playbook-nfg.pages.dev/ch00.html" | grep -c ap-quiz
```

---

## 5. 当前内容状态（v3.1）

| 章 | 汉字 | 说明 |
|---|---|---|
| ch00 学习地图 | 3,933 | 导航章，够了 |
| ch01 AI 原理 | 7,823 | 最厚，标杆 |
| ch02 发展史 | 5,449 | |
| ch03 产品全景 | 5,322 | 3.8 已补决策树+成本对比 |
| ch04 上手使用 | 5,352 | 新增 4.11 向量库选型 |
| ch05 API 成本 | 5,646 | |
| **ch06 本地部署** | **8,426** | 新增 6.13 vLLM、6.14 LoRA。**字数无上限**（用户 2026-10-30 纠正，旧的「8,500 上限/考虑拆章」作废） |
| ch07 智能体 | 6,574 | 7.8 已扩写多智能体编排 |
| ch08 逆向安全 | 5,307 | |
| ch09 变现 | 5,112 | 9.9 已补失败案例 |
| ch10 工程进阶 | 6,710 | 重写九节，v3.0 重点 |
| ch11 硬核进阶 | 5,034 | |
| ch12 附录 | 4,485 | 新增 G 节模型评测 |

**已实现的功能**：中文搜索、23 个术语悬浮卡、图片点击放大、学习进度条、36 道测验（带答案+解析）、标记本章读完、首页进度面板+3 徽章、分阶段学习路径图、阅读时间、更新日志、打印样式、RSS、sitemap、自定义 404、PWA manifest。

---

## 6. 已知问题 / 待办

| 项 | 状态 |
|---|---|
| ~~ch06 字数接近上限~~ | **已作废**：用户 2026-10-30 明确「字数没有限制」，是否拆章只看可读性与主题聚合，不看字数 |
| ch00 的 0.5–0.9 节偏薄（125–248 字） | **判断为不需要改**，导航章本来该短 |
| ch12 的 C/D/一句话合集偏薄 | **判断为不需要改**，清单汇总性质 |
| 新内容没有配图 | 代码和表格已够表达，要配图需另找素材 |
| 训练/微调方向可再深 | 目前 LoRA 只有入门流程，没讲数据构造 |

**用户提过但没做的**：
- ch07 加一节「dsh（DeepSeek Harness）插件体系」——他当时问要不要做，没定
- colibri 实测 tok/s 数据——他说"到此为止"，不要扩写

---

## 7. 环境坑（踩过的，别再踩）

**坑 1：`pids.max = 192`，Chromium 一个进程吃 124 个线程。**

构建前必须关浏览器，否则 `vitepress build` 报：
```
runtime: failed to create new OS thread (have 19 already; errno=11)
[vite:esbuild] The service was stopped
```
排查：`cat /sys/fs/cgroup/pids.current /sys/fs/cgroup/pids.max`

**坑 2：`/user` 只有 974M，常年只剩 180M。**

有 650M 被"已删除但仍被进程持有"的文件占着。构建前清 `docs/.vitepress/cache`，别囤 zip 和截图。

**坑 3：`pkill -f 'vitepress build'` 会把自己杀掉**（命令行本身含这个字符串）。按 PID 精确 kill。

**坑 4：esbuild postinstall 被拦。**

```bash
node node_modules/esbuild/install.js
```

**坑 5：项目名 ≠ 域名。**

项目 `ai-playbook`，域名 `ai-playbook-nfg.pages.dev`。部署命令用项目名。

**坑 6：VitePress 的 `docs/404.md` 在 SPA 路由下不生效。**

必须用默认主题的 `not-found` 插槽注入组件。

**坑 7：统计代码块"未标语言"时，别把结束标记 ``` 算进去。**

要用状态机成对解析。

---

## 8. 上一轮犯过的错（别再犯）

| 错 | 教训 |
|---|---|
| 把"我之前说的话"当成"用户说的话"引用 | 引用历史必须标来源 |
| 侧边栏用缩写名（"AI 原理"）而非原版"第 1 章 AI 到底什么" | 改结构前对照旧构建产物 |
| 首页功能卡片加 emoji 图标，缺字体设备显示成方框 | 装饰图标别用 emoji，或干脆不加 |
| 一度说"代码块 398 个没标语言" | 实际是 199 个块 × 2 个标记，统计口径错 |
| 说"ch12 题库 0 题" | 实际有 E1–E4 共 16 题，grep 关键词选错了 |

---

## 9. 下一个会话怎么开工

1. 读 `AGENTS.md` → `CONSTITUTION.md` → 本文件的第 5、6 节
2. 跑一遍四个检查脚本，确认基线干净
3. 问用户这次要做什么
4. 改完 → 写 changelog（`## vX.Y · YYYY-MM-DD`）→ 跑四检查 → 构建 → 部署 → **把网址发给他**
5. git 提交

**省 token 的硬要求**：不全文读 `docs/ch*.md`，用 `grep -n` 定位后只读片段；工具输出落盘再 grep；一次会话截屏不超过 10 张。
