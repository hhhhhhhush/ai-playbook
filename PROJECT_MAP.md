# PROJECT_MAP.md — AI 通关手册（ai-playbook）

> 本项目地图由线上站点于 2026-10-28 反向重建，用于在本地工作区丢失后恢复上下文。
> 标注 `[待核对]` 的条目需要对照源码/Git 历史确认。
> **字数基准**：2026-11-12（v4.65）实测，13 章合计 **195,225 汉字**。注：`check.py` 口径不含 ch12（附录规则不同），报 190,514。

---

## 0. 一句话

面向普通人的 AI 硬核教程站：13 章正文（0–12）+ 更新日志，共 **195,225 字**，12 个显式 Lab 实验，VitePress 构建，托管在 Cloudflare Pages。

| 项 | 值 |
|---|---|
| 线上地址 | https://ai-playbook-nfg.pages.dev |
| Cloudflare Pages 项目名 | `ai-playbook`（注意：域名才是 ai-playbook-nfg） |
| RSS | https://ai-playbook-nfg.pages.dev/feed.xml |
| 正文总量 | 195,225 字（13 章） |
| 页面数 | 18（13 章 + changelog + summary + data-sources + 首页 + 404） |
| ICP 备案 | 无（pages.dev 为 Cloudflare 域名，查询返回 NOT_FOUND） |
| sitemap | 已生成，含全部 17 个 URL |

---

## 1. 技术栈

| 层 | 选型 |
|---|---|
| 站点框架 | VitePress（Vue 3 + Vite），静态生成 |
| 主题 | 默认主题 + 自定义首页（hero + feature 卡片） |
| 图片 | `/images/headers/chNN.<hash>.webp` 章节头图、`/images/hero-illustration.svg` |
| 搜索 | VitePress 内置 local search |
| 进度存储 | 浏览器 localStorage（不上传） |
| 部署 | Cloudflare Pages **Direct Upload**（wrangler 直传，非 Git 集成） |
| 分析 | `[待核对]` |

---

## 2. 目录结构（重建后，源文件已丢失）

```
/user/workspace/ai-playbook/
├── PROJECT_MAP.md          ← 本文件
└── docs/                   ← 从线上抽取的正文（14 个 md）
    ├── ch00.md ~ ch12.md   ← 13 章
    └── changelog.md        ← 更新日志

以下为原项目结构，需按此重建 [待核对]：
├── docs/.vitepress/config.ts    ← 侧边栏/导航/head/meta/sitemap 配置
├── docs/public/images/          ← 章节头图、hero 图、icon-192/512
├── docs/public/robots.txt
├── scripts/                     ← 字数统计、质检、配图生成等脚本 [待核对]
├── package.json
└── wrangler.toml 或 .github/workflows/deploy.yml  ← 部署配置
```

---

## 3. 章节清单

| 章 | 文件 | 标题 | 字数 | 核心产出 / Lab |
|---|---|---|---|---|
| 0 | ch00.md | 学习地图 | 6,198 | 路线图 + 工具箱 · Lab 0-1 装好三件套 |
| 1 | ch01.md | AI 到底是什么 | 22,480 | 看懂大模型原理 · Lab 1-1 五组实验 |
| 2 | ch02.md | AI 发展史 | 17,529 | 技术脉络 · Lab 2-1 画 AI 时间线 |
| 3 | ch03.md | AI 产品全景图 | 13,198 | 工具选型决策表 · Lab 3-1 十场景配工具 |
| 4 | ch04.md | 上手使用：从会问到会干 | 18,882 | 私人知识库 + 提示词模板库 · Lab 4-1 搭 RAG |
| 5 | ch05.md | API 与成本：钱花在哪 | 18,766 | 个人成本账本 · Lab 5-1 算自己的账 |
| 6 | ch06.md | 本地部署 | 19,648 | 本地模型评测表 · Lab 6-1 测边界 |
| 7 | ch07.md | 智能体与自动化 | 14,196 | 能干活的最小 Agent · Lab 7-1 |
| 8 | ch08.md | 逆向与安全 | 14,908 | 漏洞实战报告 · Lab 8-1 DVWA 五关 |
| 9 | ch09.md | 变现与商业 | 12,801 | 可卖的服务方案 · Lab 9-1 |
| 10 | ch10.md | 工程进阶 | 14,295 | 能跑的最小 Agent（Python） · Lab 10-1 |
| 11 | ch11.md | 硬核进阶 | 15,212 | 完整逆向破解记录 · Lab 11-1 crackme |
| 12 | ch12.md | 附录 | 4,827 | 术语表 / 工具清单 / 避坑手册 / 题库 |
| — | changelog.md | 更新日志 | — | 版本记录 |

### 各章内部统一骨架

每章都按同一模板写，改稿时不要破坏：

1. `开场：<一个具体人物/场景>` —— 用故事引出痛点
2. `<章号>.<n>` 主体小节（8–12 节）
3. `行业观察：<标题>` —— 真实行业视角
4. `踩坑实录` —— 反面案例
5. `Lab <章号>-1｜<任务名>` —— 可验收实验
6. `本章自检清单` / `小测验`（3 题，答错给解析）

---

## 4. 关键功能位置

| 功能 | 位置 | 实现要点 |
|---|---|---|
| 学习进度条 | 首页「📊 我的学习进度」+ 顶部细线 | localStorage，13 章打勾，0% → 100% |
| 等级徽章 | 入门者（3 章）/ 实操派（7 章）/ 全通（11 章） | 按已读章数解锁 |
| 路径推荐器 | 首页「🧭 不知道从哪开始」 | 两个选择（身份 × 每周时长）→ 输出章节顺序 |
| 章节小测验 | 每章底部 | 3 题，点选即判，答错给解析 |
| 标记本章读完 | 每章底部按钮 | 写 localStorage |
| 全文搜索 | 顶部 Search（快捷键 K） | VitePress local search |
| 深浅色切换 | 右上角 | VitePress 内置 |
| 订阅 | /feed.xml | 需 `feed` 插件或手写 XML `[待核对]` |
| OG/SEO | `head` meta | 每页 title/description/og:image |

---

## 5. 构建与部署

```bash
# 本地开发
cd /user/workspace/ai-playbook
npm install
npm run docs:dev            # 或 npx vitepress dev docs

# 构建
npm run docs:build          # 输出 docs/.vitepress/dist

# 预览产物
npm run docs:preview

# 部署到 Cloudflare Pages（直传方式）
npx wrangler pages deploy docs/.vitepress/dist --project-name=ai-playbook

# 校验线上
curl -sL https://ai-playbook-nfg.pages.dev/sitemap.xml | grep -c '<loc>'
```

> 若走 Git 集成：push 到主分支即自动构建，构建命令 `npm run docs:build`，输出目录 `docs/.vitepress/dist`。`[待核对]`

---

## 6. 恢复记录

| 时间 | 事件 |
|---|---|
| 2026-10-28 22:42 | 工作区被重置为空目录，MEMORY.md / PROJECT_MAP.md / AGENTS.md / docs 全部丢失 |
| 2026-10-28 22:53 | 从线上站点抽取 14 个页面正文，重建 `docs/*.md`（372,157 字符，含标记） |
| 2026-10-28 22:5x | 清理 VitePress 标题锚点残留 `[​](#...)`，14 个文件全部清零 |

**线上抓取命令（可重跑）**

```bash
curl -sL https://ai-playbook-nfg.pages.dev/ch00.html -o /tmp/ch00.html
# 批量抽取脚本：/tmp/rebuild.py（bs4 解析 div.vp-doc）
```

**无法从线上恢复的内容**

- 各章 `.md` 源文件里的 HTML 注释、frontmatter、VitePress 容器语法细节
- `.vitepress/config.ts` 的侧边栏顺序与自定义 meta
- 图片原图（仅有 hash 名，需从线上 `/images/` 重新下载）
- 用户档案（MEMORY.md 属个人信息，线上不含）

---

## 7. 部署实测（2026-10-28 已验证）

**易踩的坑：项目名和域名不同名。**

| 项 | 值 |
|---|---|
| Cloudflare 项目名 | `ai-playbook` |
| Account ID | `a1bdc33c0c57d26fb2c612f924a1f486` |
| 生产域名 | `ai-playbook-nfg.pages.dev` |
| 部署方式 | Direct Upload（wrangler），**没有 Git 仓库** |
| 历史遗留 | 最早一版部署在 `ai-playbook-learning.surge.sh`（Surge，现 403 已死） |

**完整命令（已封装为 scripts/deploy.sh）**

```bash
cd /user/workspace/ai-playbook
export CLOUDFLARE_API_TOKEN=<token>
export CLOUDFLARE_ACCOUNT_ID=a1bdc33c0c57d26fb2c612f924a1f486
./scripts/deploy.sh
```

**2026-10-28 首次部署结果**

| 指标 | 值 |
|---|---|
| 构建耗时 | 9.08s |
| HTML 页面 | 16 |
| 产物大小 | 4.5 MB |
| 上传文件 | 143（新增 54，复用 89），4.23s |
| 线上校验 | 首页 200 / 22,733 字节，含进度条+路径推荐 |
| ch00 校验 | 含测验组件、标记读完、头图 |
| feed.xml | 14 条目，4,980 字节 |
| sitemap.xml | 15 个 URL |

**token 有效期**：2027-10-26（用 `GET /client/v4/user/tokens/verify` 验）

---

## 8. 更新一条内容的标准动作

```bash
# 1. 改稿（只碰 docs/*.md，别动 dist）
# 2. 一条命令：生成 RSS → 构建 → 校验 → 上传
CLOUDFLARE_API_TOKEN=<token> ./scripts/deploy.sh
# 3. 验证
curl -sL https://ai-playbook-nfg.pages.dev/ch00.html | grep -c ap-quiz
```

产物 `dist/` 是草稿，`deploy` 是把它推上线。**单向发布，覆盖式，不是双向同步。**

---

## 9. 脚本清单（v2.0 后）

| 脚本 | 作用 | 何时跑 |
|---|---|---|
| **`scripts/check-all.py`** | **一键跑完下面全部 7 项 + 合规，只输出 PASS/FAIL（v4.65 新增，跨平台）** | **每次改动** |
| `scripts/check.py` | 章节七件套完整性（开场/分节/踩坑/Lab/自检/一句话/延伸/ReadMark/Quiz），ch03–ch11 另查行业观察 | 改完章节 |
| `scripts/consistency.py` | 术语大小写、跨章引用越界、图片存在性、Lab 编号、H1 唯一性 | 改完章节 |
| `scripts/check-stats.py` | 校验正文写死的结构数：章数/Lab/题数/**代码块总数/示意图数/真代码数** | 每次改动 |
| `scripts/validate-lang.py` | 代码块语言标注是否标错 | 改完章节 |
| `scripts/update-meta.py` | 生成 chapter-meta.json（每章时长/字数），`--check` 只校验 | 每次构建前 |
| `scripts/site-check.py` | 构建产物体检：标题、图片、内部链接、组件在位、死链 | 每次构建后 |
| `scripts/deep-check.py` | 深度静态检查：图片真实性、锚点、meta、代码块/表格计数 | 每次构建后 |
| `scripts/compliance.py` | Lab 六要素、画饼、营销腔、本章产出卡、复制按钮 | 每次改动 |
| `scripts/gen-summary.py` | 从 13 章抽取每节一句话，生成 `/summary`（123 条）**不要手改 summary.md** | 改完章节 |
| `scripts/gen-feed.py` | 生成 `/feed.xml`（14 条），日期取各章 mtime | 部署前 |
| `scripts/deploy.sh` | meta → summary → RSS → 构建 → 校验 → 上传，一条命令 | 部署 |
| `scripts/fill-quiz-answers.py` | 写入 36 题答案与解析 | 题目变更时 |

**标准流程**

```bash
python scripts/check-all.py        # 8 项全绿再往下（Windows/Linux 都能跑）
python scripts/gen-summary.py      # 正文改了就重生成 /summary
CLOUDFLARE_API_TOKEN=xxx ./scripts/deploy.sh   # 内含 meta + summary + feed + build + 校验 + 上传
git add -A && git commit -m "..."  # 提交
```

> **Windows 环境注记（v4.65）**：本机没有 `python3`（只有 `python`）、没有 bash（WSL 未装）、系统禁跑 `.ps1`。
> 因此 `check-all.sh` 只是一层三行壳子，真逻辑在 `check-all.py`。部署走 Git Bash 或 WSL，或手动分步执行 `deploy.sh` 里的命令。

**git 状态**：已初始化，`.gitignore` 排除 `node_modules/`、`dist/`、`cache/`、`.cf_token`。
