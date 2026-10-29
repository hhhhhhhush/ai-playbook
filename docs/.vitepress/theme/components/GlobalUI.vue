<template>
  <div v-if="zoomSrc" class="ap-zoom-mask" @click.self="zoomSrc = ''">
    <img :src="zoomSrc" alt="" class="ap-zoom-img" />
    <button class="ap-zoom-close" aria-label="关闭" @click="zoomSrc = ''">✕</button>
    <div class="ap-zoom-hint">点击空白处关闭</div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted, nextTick, watch } from 'vue'
import { useRoute } from 'vitepress'

/* ---------- 1. 图片点击放大 ---------- */
const zoomSrc = ref('')

function onDocClick(e: MouseEvent) {
  const t = e.target as HTMLElement | null
  if (!t || t.tagName !== 'IMG') return
  const img = t as HTMLImageElement
  if (!img.closest('.vp-doc')) return
  if (img.classList.contains('ap-nozoom')) return
  zoomSrc.value = img.src
}

/* ---------- 2. 术语悬浮提示 ---------- */
const TERMS: Record<string, string> = {
  token: '模型处理文字的最小单位。一个汉字约 0.5–1.5 个 token，英文一个单词约 1.3 个。计费按它算。',
  上下文窗口: '模型一次能"记住"的最大 token 数。超了最早的内容就被挤掉，所以长对话会失忆。',
  提示词: '你发给模型的指令。角色、任务、约束、示例四要素齐全才稳。',
  RAG: '检索增强生成。先翻你的资料找出相关片段，再让模型基于片段回答，减少瞎编。',
  智能体: '能自己循环调用工具完成任务的 AI。和只会回话的聊天机器人不是一回事。',
  MCP: '模型上下文协议。把各种工具用统一接口接给 AI，相当于工具的 USB-C 接口。',
  微调: '拿特定领域数据继续训练模型，让它更懂你的场景。成本比预训练低几个数量级。',
  量化: '把权重从高精度压成低精度，用一点精度换体积和速度。Q4 是最常用的档位。',
  幻觉: '模型一本正经编造不存在的事实。具体数字、人名引用、法条条文最容易中招。',
  温度: 'temperature，控制输出随机性。调低更稳更死板，调高更活更发散。',
  中转站: '转卖 API 额度的第三方服务。便宜常来自号池共享、盗刷或模型降级，跑路风险高。',
  沙箱: '隔离的执行环境，让 AI 跑代码时不伤到你的真实系统。容器隔离是主流做法。',
  卡密: '软件授权码。验证在服务器端做的卡密，本地怎么改都没用。',
  脱壳: '把加壳程序还原成可分析状态。关键是找到 OEP，dump 内存后修复 IAT。',
  OEP: '原始入口点。程序加壳后真正的启动位置，脱壳要找的就是它。',
  IAT: '导入地址表。dump 出来的程序需要修复它才能正常运行。',
  SQLi: 'SQL 注入。把恶意 SQL 塞进输入参数，让数据库替你执行。',
  XSS: '跨站脚本。把脚本注入页面，在其他用户的浏览器里执行。',
  SSRF: '服务端请求伪造。让服务器替你去访问内网地址，常配合云元数据拿凭据。',
  越权: '用低权限身份访问高权限资源。分水平越权（同级别互相看）和垂直越权（越级操作）。',
  DVWA: 'Damn Vulnerable Web App，专门用来练手的漏洞靶场，第 8 章的 Lab 就打在它上面。',
  MoE: '混合专家。每次推理只激活部分参数，所以 8G 显存也能跑几百 B 的大模型。',
  RSS: '订阅格式。有新内容自动推给你，不用天天刷网页。本站的地址是 /feed.xml。'
}

const SKIP_TAGS = new Set([
  'CODE', 'PRE', 'A', 'SCRIPT', 'STYLE', 'BUTTON', 'TEXTAREA', 'INPUT',
  'H1', 'H2', 'H3', 'H4', 'H5', 'H6', 'SUMMARY'
])

let applied = false

function markTerms() {
  const root = document.querySelector('.vp-doc')
  if (!root) return

  const used = new Set<string>()
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
    acceptNode(node: Node) {
      const txt = node.nodeValue || ''
      if (txt.trim().length < 2) return NodeFilter.FILTER_REJECT
      let p = (node as Text).parentElement
      while (p && p !== root) {
        if (SKIP_TAGS.has(p.tagName) || p.classList.contains('ap-term')) {
          return NodeFilter.FILTER_REJECT
        }
        p = p.parentElement
      }
      return NodeFilter.FILTER_ACCEPT
    }
  } as NodeFilter)

  const nodes: Text[] = []
  while (walker.nextNode()) nodes.push(walker.currentNode as Text)

  for (const node of nodes) {
    const text = node.nodeValue || ''
    let best: { k: string; i: number } | null = null
    for (const k of Object.keys(TERMS)) {
      if (used.has(k)) continue
      const i = text.indexOf(k)
      if (i < 0) continue
      if (!best || i < best.i || (i === best.i && k.length > best.k.length)) {
        best = { k, i }
      }
    }
    if (!best) continue

    const { k, i } = best
    const before = text.slice(0, i)
    const after = text.slice(i + k.length)
    const span = document.createElement('span')
    span.className = 'ap-term'
    span.setAttribute('data-tip', TERMS[k])
    span.textContent = k

    const parent = node.parentNode
    if (!parent) continue
    const frag = document.createDocumentFragment()
    if (before) frag.appendChild(document.createTextNode(before))
    frag.appendChild(span)
    if (after) frag.appendChild(document.createTextNode(after))
    parent.replaceChild(frag, node)
    used.add(k)
  }
  applied = true
}

const route = useRoute()

async function run() {
  await nextTick()
  setTimeout(markTerms, 60)
}

onMounted(() => {
  document.addEventListener('click', onDocClick)
  run()
})

onUnmounted(() => {
  document.removeEventListener('click', onDocClick)
})

watch(
  () => route.path,
  () => {
    applied = false
    run()
  }
)
</script>
