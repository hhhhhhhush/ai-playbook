import { defineConfig } from 'vitepress'

const SITE = 'https://ai-playbook-nfg.pages.dev'

// 章节短名（与首页进度条保持一致）
const chapters = [
  ['ch00', '学习地图'],
  ['ch01', 'AI 原理'],
  ['ch02', '发展史'],
  ['ch03', '产品全景'],
  ['ch04', '上手使用'],
  ['ch05', 'API 成本'],
  ['ch06', '本地部署'],
  ['ch07', '智能体'],
  ['ch08', '逆向安全'],
  ['ch09', '变现'],
  ['ch10', '工程进阶'],
  ['ch11', '硬核进阶'],
  ['ch12', '附录']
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
    ['meta', { property: 'og:description', content: '13 章 7 万多字，原理讲透、工具会用、动手能做、边界清楚。' }],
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
      { text: '更新日志', link: '/changelog' }
    ],

    sidebar: [
      {
        text: '正文',
        items: chapters.map(([id, name]) => ({
          text: name,
          link: `/${id}`
        }))
      },
      {
        text: '其他',
        items: [{ text: '更新日志', link: '/changelog' }]
      }
    ],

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
      message: '本手册用于学习与研究，技术内容请在自己拥有或获得授权的环境中实践。',
      copyright: '© 2026 AI 通关手册'
    }
  }
})
