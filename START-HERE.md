# 给接手这个项目的 AI：从这里开始

这个包是「AI 通关手册」的完整源码。**按顺序读，不要跳。**

> **v4.65 更新**：四份交接文档此前放在压缩包根目录（与 `ai-playbook/` 平级），接手方只 `ls ai-playbook/` 就会漏掉，误判"不存在"。**现已全部移入本目录内部。**

## 1. 先读这四份（就在本目录）

| 文件 | 是什么 | 优先级 |
|---|---|---|
| `AGENTS.md` | 工作区铁律。**重点第 3.5 节「活数据铁律」**，第 9–13 节是 Windows 环境坑和 v4.65 新增 | 必读 |
| `PROGRESS.md` | 交接文档。**看末尾「第二部分·补 2 · v4.65」**，那是当前状态 | 必读 |
| `MEMORY.md` | 用户档案：怎么跟他沟通 | 必读 |
| `HANDOFF.md` | 上一轮的历史交接（较早，可略读） | 选读 |

## 2. 跑基线（Windows）

```powershell
chcp 65001 | Out-Null
$env:PYTHONUTF8=1
cd ai-playbook
npm install
node node_modules/esbuild/install.js     # 必需，npm 会拦 esbuild 的 postinstall
python scripts/check-all.py              # 必须 8 项全 PASS
```

**Linux / macOS** 用 `python3 scripts/check-all.py` 或 `./scripts/check-all.sh`（后者已改成自动探测解释器）。

## 3. 部署

**Windows（这台机器的实际做法）**：

```powershell
$env:CLOUDFLARE_API_TOKEN=(Get-Content .cf_token -Raw).Trim()
$env:CLOUDFLARE_ACCOUNT_ID="a1bdc33c0c57d26fb2c612f924a1f486"
npx --yes wrangler@3 pages deploy docs/.vitepress/dist --project-name=ai-playbook --branch=main --commit-dirty=true
python scripts/verify-live.py      # 部署后必跑
```

**Linux / macOS**：`CLOUDFLARE_API_TOKEN=$(cat .cf_token) ./scripts/deploy.sh`

token 去 Cloudflare 后台 → My Profile → API Tokens → `ai-playbook-deploy` → **Roll**。
**这个值只在生成时显示一次，拿不到就得 Roll 一个新的。** 包里没有 token，这是故意的。

## 4. 五条铁律（违反任一条都算做错）

1. **会变的数据不许写死**——时长/字数走 `chapter-meta.json`，结构数（含代码块数）由 `check-stats.py` 校验
2. **每次改动必写 `docs/changelog.md`**，格式 `## vX.Y · YYYY-MM-DD`
3. **构建前必须关浏览器**，否则 pids 打满报 `newosproc`（Linux 上的坑，Windows 一般不会）
4. **不全文读 `docs/ch*.md`**，先 grep 定位再读片段（用户对 token 极敏感）
5. **部署后必须验活** 再报完成

## 5. 目录速览

```
ai-playbook/
├── docs/               13 章正文 + changelog + summary + data-sources
├── scripts/            check-all.py（8 项）/ deploy.sh / update-meta.py / gen-summary.py
│                       check-stats.py / check-token.py / verify-live.py
├── docs/.vitepress/    配置 + theme 组件（10 个 Vue）
├── AGENTS.md           铁律（含 Windows W1–W8 八个坑）
├── PROGRESS.md         滚动交接（看 v4.65 那节）
├── MEMORY.md           用户档案
├── HANDOFF.md          历史交接
├── START-HERE.md       本文件
└── .git/               完整历史（无远程仓库，本包是唯一副本）
```

## 6. 当前版本

**v4.65 · 2026-11-12**，线上已部署验证（8 端点全 200）。
check-all 8 项全 PASS，18 页，死链 0，479 个代码块（示意图 337 / 真代码 142）。
