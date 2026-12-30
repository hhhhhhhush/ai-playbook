---
layout: page
pageClass: ap-home
title: AI 通关手册
titleTemplate: false
---

<style>
.ap-home .container { max-width: 900px; margin: 0 auto; padding: 32px 20px; font-family: system-ui, -apple-system, "PingFang SC", "Microsoft YaHei", sans-serif; background: #f5f7fa; }
.ap-home .header { text-align: center; margin-bottom: 28px; }
.ap-home h1 { font-size: 36px; color: #1a1a1a; margin: 0 0 10px; letter-spacing: 0.5px; }
.ap-home .subtitle { color: #666; font-size: 17px; margin-bottom: 20px; line-height: 1.6; }
.ap-home .action-bar { display: flex; gap: 12px; flex-wrap: wrap; justify-content: center; align-items: center; margin-bottom: 32px; }
.ap-home .btn-primary { background: #253b70; color: #fff; padding: 9px 18px; border-radius: 8px; text-decoration: none; font-weight: 500; }
.ap-home .btn-primary:hover { background: #48b8d0; }
.ap-home .meta-tag { background: #e8edf6; color: #444; padding: 6px 10px; border-radius: 8px; font-size: 13px; line-height: 1; }
.ap-home .hero-card { border-radius: 12px; overflow: hidden; margin-bottom: 24px; box-shadow: 0 6px 18px rgba(37, 59, 112, 0.12); background: #253b70; }
.ap-home .hero-card img { display: block; width: 100%; height: auto; }
.ap-home .footer-note { text-align: center; color: #555; font-size: 15px; margin-bottom: 24px; }

/* 深色模式：不改规范色，只把卡片周围的页面底色交给 VitePress 变量 */
.dark .ap-home .container { background: var(--vp-c-bg); }
.dark .ap-home h1 { color: var(--vp-c-text-1); }
.dark .ap-home .subtitle { color: var(--vp-c-text-2); }
.dark .ap-home .footer-note { color: var(--vp-c-text-2); }
.dark .ap-home .meta-tag { background: var(--vp-c-bg-soft); color: var(--vp-c-text-2); }
</style>

<div class="container">
  <div class="header">
    <h1>AI 通关手册</h1>
    <div class="subtitle">写给普通人的 AI 入门与工程教程 — 从「猜下一个字」，到一个能替你干活的 AI 工作台</div>
    <div class="action-bar">
      <a href="https://ai-playbook-nfg.pages.dev" class="btn-primary">在线阅读</a>
      <span class="meta-tag">MIT</span>
      <span class="meta-tag">last commit · today</span>
      <span class="meta-tag">stars · 0</span>
    </div>
  </div>

  <div class="hero-card">
    <img src="/banner.png" alt="AI 通关手册 从 0 到 1 学透 AI" width="100%">
  </div>

  <div class="footer-note">
    13 章 · 12 个动手 Lab · 四条阅读路线 · 全站可离线当工具书查阅
  </div>
</div>



<ProgressTracker />

## 这本书只干一件事

**帮你造出一个属于你自己的 AI 工作台。**

不是比喻。它会真的存在：一个你随时能打开、用你自己的资料回答、能自己上网查东西、每天定时自己跑、最后能给别人用的东西。

全书 13 章，就是给这个工作台一块一块装零件。**下面按“定版路线的主线顺序”排**（不是章节号顺序）：

| 主线顺序 | 工作台的状态 | 在哪一章 |
|---|---|---|
| 1 | 看懂 AI 是什么、算出每个任务花多少钱 | [第 1 章](/ch01) · [第 5 章 API 与成本](/ch05) |
| 2 | 能按你的规矩说话、读你自己的资料（RAG） | [第 4 章 上手使用](/ch04) |
| 3 | 自己会调工具、会上网查（Agent） | [第 7 章 智能体](/ch07) |
| 4 | 跑在你自己电脑上，一分钱不花 | [第 6 章 本地部署](/ch06)（技术路线） |
| 5 | 写得出带护栏的 Agent 代码 | [第 10 章 工程进阶](/ch10)（技术路线） |
| 6 | 别人愿意为它付钱 | [第 9 章 变现](/ch09) |

**不同路线的顺序不一样**：打工人/手机路线是 0→1→3→4→5→7→9；技术路线是 0→1→3→4→5→6→7→10→9；安全路线是 0→1→3→4→8→11。完整对照见下面“学习路线”。

**读完你会拿走三样东西：**

1. **一个能跑的工作台**——不是笔记，不是收藏夹，是能打开就用的东西
2. **一套能复用的方法**——换个场景你能重新搭一遍
3. **一副能判断的眼睛**——知道什么任务不该用 AI、一个方案会在哪崩、这活接不接

> 不知道从哪开始？直接翻[第 1 章](/ch01)，先跑一段 15 行的程序，亲手看见 AI「猜下一个字」。

## 读完你能带走什么

不是"读过 13 章"，是四层能力。**读完后 L1 会稳，L2 靠动手做实，L3 部分达标，L4 起步**——不会替你保证"学完就是专家"：

| 层级 | 你能做到 | 怎么算真的会了 |
|---|---|---|
| **L1 会用** | 每天用 AI 完成写作、总结、翻译、改稿；知道什么活**不该**交给它 | 5 分钟内让 AI 产出一份你能直接发出去的稿子 |
| **L2 会搭** | 独立做出别人能用的东西：知识库、客服机器人、自动化流程 | 你搭的东西，同事或朋友**真的在用** |
| **L3 能改** | 改得动开源项目、会 LoRA 微调且知道什么场景**不该**微调、能自己设计评测 | 给一个开源项目加上你要的功能，而且跑得起来（需要你在真项目里练） |
| **L4 能判断** | 给你一个需求，30 分钟内说出方案、成本量级、最大风险，以及**要不要接** | 老板问"我们要不要上 AI"，你能当场给出可执行的答复（判断力靠你自己踩坑长出来） |

**四层不是"读完自动获得"，是"每一层都得动手做过一次"。** 书里的 12 个 Lab 就是为了这个——

| 你可能会做的 | 对应 Lab |
|---|---|
| 搭一个能回答公司文档的机器人 | Lab 4-1 / 7-1 |
| 算清自己每月该花多少 API 费 | Lab 5-1 |
| 判断自己该不该买显卡做本地部署 | Lab 6-1 |
| 亲手打穿一个漏洞、拆一个程序 | Lab 8-1 / 11-1 |
| 写一个带刹车、不会烧钱的 Agent | Lab 10-1 |

## 你该从哪开始？

13 章，最容易死在"从哪读"。选两个选项，我按你的情况排一条路出来：

<PathPicker />

<StudyPlan />

## 这个站怎么用

- **每章底部有小测验**：3 道题，点选项立刻判对错，答错给解析
- **「标记本章读完」**：点一下记录进度，关掉浏览器再回来还在（存在你本机浏览器，不上传）
- **顶部搜索**：按关键词找内容，比如搜「沙箱」「中转站」「量化」
- **深浅色切换**：右上角太阳/月亮图标
- **顶部细线**是阅读进度条

## 建议的起手式

1. 先读第 0 章，花约 20 分钟搞清楚路线（全程纯阅读约 10 小时，含 Lab 需要数周）
2. 按你选定的路线走，每章做完必做 Lab 再自测
3. 卡住的地方记下来，带着问题往下读，往往后面就解释了
4. 想直接看能用的东西：第 4 章（提示词模板）、第 5 章（省钱）、第 7 章（智能体）

## 这本书适合谁

**先看准备好这些**：一台电脑（或按手机路线学）、装软件的权限、一个 AI 账号、少量 API 预算、每天约一小时、能坚持数周。

**如果你是下面这种人，这本手册就是写给你的：**

- 刷了很多 AI 视频，收藏了一堆教程，但真到用的时候还是只会"打开对话框打字"
- 听过 token、API、智能体、MCP、逆向这些词，但没人给你讲清楚它们到底是什么
- 想用 AI 挣钱，但不知道钱在哪、坑在哪、自己该从哪下手
- 想学技术，但一看到"神经网络""反向传播"就犯困

**不适合谁：**

- 只有手机、想学完后半程（本地部署/Docker/逆向）的人——手机路线只能学前半程，后半程只读结论
- 想要"三天速成月入十万"的人——这本手册不卖这个梦
- 已经有扎实机器学习基础、想学模型训练的人——这里讲的是使用和工程，不是炼丹
- 不想动手、只想找现成产品套用的人

## 怎么读

1. **先读第 0 章**，搞清楚学习路径，别一上来就啃硬骨头
2. **按顺序读 1-4 章**，这是所有人的地基
3. **第 5-7 章按需挑**，想省钱看第 5 章，想本地跑看第 6 章，想搭智能体看第 7 章
4. **第 8 章和第 11 章是深水区**，看不懂先跳过，回头再来
5. **每章的必过门 Lab 必须做**，挑战门按需选做；光看不动手等于看健身视频减肥

## 学习路线

<RouteTable />

## 章节清单

| 章 | 标题 | 设备 | 你会得到什么 |
| --- | --- | --- | --- |
| 0 | [学习地图](/ch00) | 📱💻 | 一张路线图 + 装好的工具箱 |
| 1 | [AI 到底是什么](/ch01) | 📱💻 | 看懂 AI 为什么聪明、为什么犯傻 |
| 2 | [AI 发展史](/ch02) | 📱💻 | 看懂这波 AI 是怎么来的 |
| 3 | [产品全景图](/ch03) | 📱💻 | 一张工具选型决策表 |
| 4 | [上手使用](/ch04) | 📱💻 | 一个能回答你资料的原型 + 提示词模板库 |
| 5 | [API 与成本](/ch05) | 📱💻 | 一份个人成本账本 |
| 6 | [本地部署](/ch06) | 💻 | 一份自己的模型评测表 |
| 7 | [智能体与自动化](/ch07) | 📱💻 | 一个能干活的智能体 |
| 8 | [逆向与安全](/ch08) | 💻 | 选修：漏洞原理与防御拆解 |
| 9 | [变现与商业](/ch09) | 📱💻 | 一份能卖的服务方案 |
| 10 | [工程进阶](/ch10) | 💻 | 一个能跑的最小 Agent |
| 11 | [硬核进阶](/ch11) | 💻 | 选修：护栏骨架 + 验证模式判断法 |
| 12 | [附录](/ch12) | 📱💻 | 术语表、工具清单、题库 |

## 订阅更新

不想每次手动来看？把下面这个地址丢进任意 RSS 阅读器（Feedly / Inoreader / Follow / 任意客户端），有新章节或大改动会自动推给你：

```
https://ai-playbook-nfg.pages.dev/feed.xml
```

也可以直接访问：[/feed.xml](/feed.xml)

> 更新频率不高（基本是攒一批改一次），所以订阅比天天刷更省事。
