# RESUME.md — 30 秒接管（新会话先读这一页）

> 生成于 2026-11-12 · 读完这页即可继续，不要读对话历史。

## 一句话状态

13 章 AI 教程静态站，**v4.67 已上线**（https://ai-playbook-nfg.pages.dev）。
基线 8/8 全通过（192,307 汉字 / 481 代码块 / 18 页 / 0 死链）。
**当前没有未发布的改动**，工作区与线上一致。

---

## 基线跑法（改任何东西之前先跑一遍）

```powershell
chcp 65001 | Out-Null; $env:PYTHONUTF8=1
cd "E:\WorkBuddy专用\ai-playbook"
python scripts\check-all.py
```

八项：结构 / 一致性 / 数据口径 / 语言标注 / 元数据 / 构建 / 产物 / 脚本合规。
**任何一项红就别往下走。**

---

## 发布流程（四步，缺一步算没做完）

1. 改内容
2. `python scripts\check-all.py` → 8/8 PASS
3. **追加 `docs/changelog.md` 一条 `## vX.Y · YYYY-MM-DD`**（漏写 = 未完成）
4. 构建 + 部署 + 验证：

```powershell
chcp 65001 | Out-Null; $env:PYTHONUTF8=1
cd "E:\WorkBuddy专用\ai-playbook"
npm.cmd run docs:build
$env:CLOUDFLARE_API_TOKEN=(Get-Content .cf_token -Raw).Trim()
$env:CLOUDFLARE_ACCOUNT_ID="a1bdc33c0c57d26fb2c612f924a1f486"
npx.cmd --yes wrangler@3 pages deploy docs/.vitepress/dist --project-name=ai-playbook --branch=main --commit-dirty=true
python scripts\verify-live.py
```

---

## 还没做的（按价值排序）

| 级别 | 事项 | 现状 |
|---|---|---|
| P1 | **ch10 全链路真跑** | 10.1+10.6 拼过 exit 0；10.2→10.7→10.8→10.12 未拼 |
| P1 | **ch10 四个块没跑过** | `compress`（缺 `client`+`json`）、FORBIDDEN 危险命令块、两个 pytest 块（要 `tmp_path`/`monkeypatch`）、`draft_reply`（缺 `client`+`retrieve`） |
| P2 | ch10 `run_sandboxed` 无法在本机跑 | `resource` 仅 POSIX；只能静态检查 |
| P2 | `update-meta.py --check` 在 check 模式也写文件 | 未修 |
| P2 | 「术语首次出现处都有解释」 | 脚本测不了，只能人看 |
| P2 | 「同一真实案例没跨章重复」 | 脚本测不了，只能人看 |

---

## 已核验正确 —— 不要再查（省 token）

- **36 道测验答案值全对**（v4.66 逐题核过）
- **ch08 注册机 16 步验算**，终值 87321 正确
- **ch05 四大表 30+ 处计算**、**ch06 三个显存计算 16/16**
- **ch01 token = 28**（tiktoken `cl100k_base` 实测；`o200k_base` 是 16）
- **ch10 上下文 55,000/210,000**、**ch11 Lab 字节级验证**、**12 个「一句话记住」全匹配**
- **13 章围栏全部闭合**（`state = 0`）
- **MCP 2026-07-28 规范 8 项变更**已核
- **8 个 Star 数**（2026-10-30 快照；线上 11-12 实测已涨属正常漂移，别报错）

---

## 硬约束（违反就是白干）

1. **每次改动必须追加 changelog 再部署**。部署后才发现漏写，就得再部署一次。
2. **项目名 `ai-playbook` ≠ 域名 `ai-playbook-nfg`**，永远别换。
3. **不全文读 `docs/ch*.md`**。`grep -n` 定位 → `read --offset/--limit` ≤80 行。要通读就写脚本统计，只把数字带回来。
4. **写死数字必须同时加校验规则**到 `scripts/check-stats.py`。没有校验的硬编码 = 定时炸弹。
5. **章节模板五件套**：开场故事 → 主体小节 → 行业观察 → 踩坑实录 → Lab。
6. **字数不设上下限**，唯一标准是读者读得懂。

---

## Windows 环境坑（每条都踩过）

| 坑 | 症状 | 解 |
|---|---|---|
| 没有 `python3` | `python3: not found` | 用 `python` |
| 没有 bash | `.sh` 跑不了 | 逻辑写 `.py` |
| `.ps1` 被禁 | `UnauthorizedAccess` | 别写 PowerShell 脚本，写 Python |
| `npm` 被拦 | 解析成 `npm.ps1` | 用 `npm.cmd` / `npx.cmd` |
| 中文乱码 | `UnicodeEncodeError: gbk` | 每条命令前 `chcp 65001` + `$env:PYTHONUTF8=1` |
| `curl` 超时 | pages.dev 打不通 | `Invoke-WebRequest -TimeoutSec 40` 或 `verify-live.py` |
| `python -c` 带中文 | `ParserError` | 写成 `.py` 文件再跑 |
| `Select-Object FullName` | 输出被截断成 1 行 | 用 `ForEach-Object { "$($_.Length)`t$($_.FullName)" }` |
| `Get-ChildItem -Filter` | `CannotConvertArgument` | 只吃单个字符串，多个用 `-Include` |
| 代码块内三反引号 | 吞掉后面正文（实测吞 200 行） | 永远别在块内写 ``` |

---

## 上下文与压缩（用户关心的问题）

- `compaction-basic` 已配 `thresholdRatio: 0.5`（`cordis.patch.yml` L536-544），
  另有 `/compact` 手动命令（`dsh-command-compact`，无参数）。
- **但配置的触发阈值按 token 算，不按 GUI 百分比算。** `deepseek-v4.1-flash-free`
  解析出的 `contextWindow` 是 1,000,000，所以压缩真正触发在 ~50 万 token。
  GUI 显示的 76% 是另一回事（累计用量/步数），两者不同量。
- **压缩是 harness 行为，模型无法主动调用**。真保险是这份 `RESUME.md`——
  会话卡住就开新会话读这一页。

---

## 环境速查

| 项 | 值 |
|---|---|
| 工作区 | `E:\WorkBuddy专用\ai-playbook` |
| 线上 | https://ai-playbook-nfg.pages.dev |
| 当前线上版本 | **v4.67** |
| 本次部署 | `2fecc44e.ai-playbook-nfg.pages.dev` |
| CF token | `.cf_token`（53 字符，gitignored） |
| Account ID | `a1bdc33c0c57d26fb2c612f924a1f486` |
| 本地预览 | `npm.cmd run docs:dev` |
