# AI 通关手册

写给普通人的 AI 入门与工程教程：从看懂模型，到搭出一个属于自己的 AI 工作台。

**在线阅读：<https://ai-playbook-nfg.pages.dev>**

## 这本书讲什么

全书 13 章（第 0–12 章），主线是从零造一个能用的 AI 工作台，配 12 个动手 Lab 和每章自测题：

| 部分 | 章节 | 内容 |
|---|---|---|
| 地基 | 0–3 | 学习路线、大模型原理、工具选择、上手使用 |
| 动手 | 4–7 | 提示词与 RAG、API 与成本、本地部署、智能体 |
| 进阶 | 8–11 | Web 安全、变现、Agent 工程、逆向与授权验证 |
| 工具书 | 12 | 术语表、工具清单、避坑手册、题库、数字人识别 |

四条阅读路线（打工人 / 技术 / 安全 / 手机）见首页与第 0 章。

## 技术栈

- [VitePress](https://vitepress.dev/) 静态站，主题里带自定义 Vue 组件（路线选择、进度追踪、术语提示、阅读进度条）
- 内容为 Markdown，位于 `docs/`
- 校验与构建脚本位于 `scripts/`

## 本地运行

```bash
npm install
npm run docs:dev      # 本地预览
npm run docs:build    # 构建到 docs/.vitepress/dist
```

校验（结构 / 一致性 / 数据口径 / 语言标注 / 元数据 / 构建 / 产物 / 脚本合规）：

```bash
python scripts/check-all.py
```

> Windows 上请用 `python`（没有 `python3`）与 `npx.cmd`。

## 目录结构

```text
docs/
  ch00.md ~ ch12.md      正文章节
  index.md               首页
  summary.md             一句话速览
  changelog.md           公开更新日志
  data-sources.md        数据来源与核对清单
  about.md               关于与反馈
  .vitepress/            站点配置、主题组件、数据
scripts/                 校验、生成、部署脚本
internal/                开发日志（不随站点发布）
```

## 许可证与转载

内容版权归作者 **-山里人** 所有。代码示例与脚本可自由用于学习与个人项目；整书内容转载请注明来源与链接。

## 反馈

见站点 [关于与反馈](https://ai-playbook-nfg.pages.dev/about) 页面，或在仓库提 Issue（请附页面路径、小节、截图或报错原文）。
