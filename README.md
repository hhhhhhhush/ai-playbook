<div align="center">

# AI 通关手册

**写给普通人的 AI 入门与工程教程 —— 从「猜下一个字」，到一个能替你干活的 AI 工作台。**

[![在线阅读](https://img.shields.io/badge/%E5%9C%A8%E7%BA%BF%E9%98%85%E8%AF%BB-ai--playbook--nfg.pages.dev-253b70?style=for-the-badge)](https://ai-playbook-nfg.pages.dev)
[![License](https://img.shields.io/badge/license-MIT-e8edf6?style=flat-square&labelColor=e8edf6)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/hhhhhhhush/ai-playbook?style=flat-square&label=last%20commit&labelColor=e8edf6&color=e8edf6)](https://github.com/hhhhhhhush/ai-playbook/commits/main)
[![Stars](https://img.shields.io/github/stars/hhhhhhhush/ai-playbook?style=flat-square&label=stars&labelColor=e8edf6&color=e8edf6)](https://github.com/hhhhhhhush/ai-playbook/stargazers)

<a href="https://ai-playbook-nfg.pages.dev"><img src="https://raw.githubusercontent.com/hhhhhhhush/ai-playbook/main/docs/public/banner.png" width="900" alt="AI 通关手册"></a>

*13 章 · 12 个动手 Lab · 四条阅读路线 · 全站可离线当工具书查*

</div>

---

## 这是什么

一本中文 AI 入门书，主线只有一件事：**从零造一个属于自己的 AI 工作台**。

不是概念百科，也不打算讲完所有模型。每一章都往那个工作台上装一个零件——先让它按你的格式说话，再让它读你的资料、调工具、跑在本地、最后能拿去换钱。每章配一个动手 Lab，做不出来就不算学会。

## 书里有什么

| 部分 | 章节 | 你会拿到什么 |
| :-- | :-- | :-- |
| 地基 | 0–3 | 一张路线图、看懂 token/上下文/幻觉、会选工具 |
| 动手 | 4–7 | 提示词与 RAG、算清 API 账、本地部署、智能体 |
| 进阶 | 8–11 | Web 安全与逆向、变现、Agent 工程、授权验证 |
| 工具书 | 12 | 术语表、工具清单、避坑手册、题库、数字人识别 |

有三条路可以走：**打工人**（跳过硬核章）、**技术**（一路做到底）、**安全**（8–11 支线）。手机上能学哪几章，首页有标注。

## 在线阅读

主站托管在 Cloudflare Pages：

> **<https://ai-playbook-nfg.pages.dev>**

- 手机打开也能读，长篇表格和代码块会横向滚动
- 学习进度存在浏览器本地（`localStorage`），不上传
- 读完能拿的产出、每章自测题，站内都有

## 本地跑

```bash
npm install
npm run docs:dev      # 本地预览 http://localhost:5173
npm run docs:build    # 构建到 docs/.vitepress/dist
```

改完内容跑一遍校验（结构 / 一致性 / 统计口径 / 构建 / 产物 / 合规）：

```bash
python scripts/check-all.py
```

> Windows 上用 `python`（没有 `python3`）和 `npx.cmd`。

## 项目结构

```text
docs/
├─ ch00.md ~ ch12.md     13 章正文
├─ index.md              首页
├─ summary.md            一句话速览
├─ changelog.md          更新日志（每版都有）
├─ data-sources.md       数据来源与核对清单
├─ about.md              关于与反馈
├─ public/images/        插画与头图
└─ .vitepress/           站点配置、主题组件、数据
scripts/                 校验、生成、部署脚本
internal/                开发日志（不上站）
```

主题里有自己写的 Vue 组件：学习路线选择、阅读进度追踪、顶部阅读进度条、术语悬浮提示、章节导语卡片。

## 最近在改什么

更新日志见 [docs/changelog.md](docs/changelog.md)。最近的几轮主要集中在：

- 逐章「一章一验」：每章对一遍代码能否跑、数字能否算、说法是否过头
- 第四章 RAG Lab 补了 `size/overlap` 校验与无命中阈值
- 第六章 Lab 6-1 把 `qwen3:4b` 和正文口径统一
- 第十章补了最小 Python 桥接、Docker 收紧参数、`Budget` 单价更新
- 移动端 390px 溢出修了两处：术语悬浮卡与宽表格
- 接入 GitHub：署名 `-山里人`，加 MIT 许可证

## 贡献与反馈

- 内容有错、过时、前后矛盾 → 开 Issue，附页面路径 + 小节 + 截图或报错原文
- Lab 做不出来 → 说明哪一步、什么报错、用的什么环境
- 手机端排版问题 → 附机型与浏览器

反馈时不要贴令牌、密码或别人的个人信息。

## 许可

- 代码与脚本：**MIT**，见 [LICENSE](LICENSE)
- 正文字与插画版权归作者 **-山里人**，转载请注明出处与链接

---

<div align="center">

**如果这本手册帮到了你，点个 Star 就当请作者喝口茶。**

<a href="https://star-history.com/#hhhhhhhush/ai-playbook&Date">
<img src="https://api.star-history.com/svg?repos=hhhhhhhush/ai-playbook&type=Date" width="560" alt="Star History">
</a>

</div>
