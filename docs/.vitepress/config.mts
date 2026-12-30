import { defineConfig } from 'vitepress'

const SITE = 'https://ai-playbook-nfg.pages.dev'

// 侧边栏标题：与线上原版一致，用「第 N 章 标题」完整格式
const chapters = [
  ['ch00', '第 0 章 学习地图'],
  ['ch01', '第 1 章 AI 到底是什么'],
  ['ch02', '第 2 章 AI 发展史'],
  ['ch03', '第 3 章 产品全景图'],
  ['ch04', '第 4 章 上手使用'],
  ['ch05', '第 5 章 API 与成本'],
  ['ch06', '第 6 章 本地部署'],
  ['ch07', '第 7 章 智能体与自动化'],
  ['ch08', '第 8 章 逆向与安全'],
  ['ch09', '第 9 章 变现与商业'],
  ['ch10', '第 10 章 工程进阶'],
  ['ch11', '第 11 章 硬核进阶'],
  ['ch12', '第 12 章 附录']
]

const chapterMap = Object.fromEntries(chapters)

// 主线分组：读者每走完一段，AI 工作台就多一块能力
const partGroups = [
  {
    text: '开始 · 先看地图',
    items: ['ch00']
  },
  {
    text: '第一部分 · 建立地基（看懂 AI 是什么）',
    items: ['ch01', 'ch02', 'ch03']
  },
  {
    text: '第二部分 · 让它开口（会问、会算钱）',
    items: ['ch04', 'ch05']
  },
  {
    text: '第三部分 · 给它记忆和手脚（本地部署 + 智能体）',
    items: ['ch06', 'ch07']
  },
  {
    text: '第四部分 · 拆解、工程与商业化',
    items: ['ch08', 'ch09', 'ch10', 'ch11']
  },
  {
    text: '附录',
    items: ['ch12']
  }
]

export default defineConfig({
  lang: 'zh-CN',
  title: 'AI 通关手册',
  titleTemplate: ':title | AI 通关手册',
  description: '从 0 到 1 学透 AI：原理讲透、工具会用、动手能做、边界清楚——一本写给普通人看的硬核教程',
  cleanUrls: false,
  lastUpdated: false,
  ignoreDeadLinks: true,

  sitemap: {
    hostname: SITE,
    transformItems: (items) => items.filter((i) => !i.url.includes('404'))
  },

  head: [
    ['link', { rel: 'icon', href: '/favicon.ico' }],
    ['link', { rel: 'apple-touch-icon', href: '/icon-192.png' }],
    ['meta', { name: 'theme-color', content: '#3451b2' }],
    ['meta', { property: 'og:type', content: 'website' }],
    ['meta', { property: 'og:site_name', content: 'AI 通关手册' }],
    ['meta', { property: 'og:title', content: 'AI 通关手册 — 从 0 到 1 学透 AI' }],
    ['meta', { property: 'og:description', content: '13 章，原理讲透、工具会用、动手能做、边界清楚。' }],
    ['meta', { property: 'og:image', content: `${SITE}/images/hero-illustration.svg` }],
    ['meta', { name: 'twitter:card', content: 'summary_large_image' }],
    ['link', { rel: 'alternate', type: 'application/rss+xml', title: 'AI 通关手册', href: '/feed.xml' }]
  ],

  markdown: {
    lineNumbers: true
  },

  themeConfig: {
    logo: '/icon-192.png',
    siteTitle: 'AI 通关手册',

    nav: [
      { text: '开始学习', link: '/ch00' },
      { text: '一句话速览', link: '/summary' },
      { text: '数据来源', link: '/data-sources' },
      { text: '关于与反馈', link: '/about' },
      { text: '更新说明', link: '/changelog' }
    ],

    // 四段式分区：每段对应「AI 工作台」的一个阶段，见 ch00 主线说明
    sidebar: partGroups.map((g) => ({
      text: g.text,
      collapsed: false,
      items: g.items.map((id) => ({ text: chapterMap[id], link: `/${id}` }))
    })),

    search: {
      provider: 'local',
      options: {
        translations: {
          button: { buttonText: '搜索', buttonAriaLabel: '搜索' },
          modal: {
            noResultsText: '无结果',
            resetButtonTitle: '清除',
            footer: {
              selectText: '选择',
              navigateText: '切换',
              closeText: '关闭'
            }
          }
        }
      }
    },

    outline: { level: [2, 3], label: '本页目录' },
    docFooter: { prev: '上一篇', next: '下一篇' },
    darkModeSwitchLabel: '主题',
    sidebarMenuLabel: '目录',
    returnToTopLabel: '回到顶部',
    langMenuLabel: '语言',
    externalLinkIcon: true,

    footer: {
      message: '本手册用于学习与研究，技术内容请在自己拥有或获得授权的环境中实践。发现错误？<a href="/about.html">反馈入口</a>',
      copyright: '© 2026 AI 通关手册 · -山里人'
    }
  }
})
