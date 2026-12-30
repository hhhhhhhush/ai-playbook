<template>
  <div class="ap-progress">
    <div class="ap-progress-head">
      <span class="ap-progress-title">📊 我的学习进度</span>
      <span class="ap-progress-stat">
        已标记读完 {{ done.length }} / {{ total }} 章（{{ pct }}%）· 约剩 {{ remainText }} · 数据只存你的浏览器
      </span>
    </div>

    <div class="ap-bar"><div class="ap-bar-fill" :style="{ width: pct + '%' }"></div></div>

    <div v-if="route" class="ap-route-progress">
      <span class="ap-route-name">当前路线：{{ route.name }}</span>
      <span class="ap-route-count">主线已读完 {{ routeDone }} / {{ routeTotal }} 章（{{ routePct }}%）</span>
      <span class="ap-route-skip">第 8、11 章为选修支线，不计入主线通关</span>
    </div>
    <div v-else class="ap-route-progress">
      <span class="ap-route-count">还没有选择学习路线，可在下方路径选择器里选一个。</span>
    </div>

    <!-- 续读：一键回到上次读到的章节和段落 -->
    <div class="ap-continue-row">
      <button v-if="last" class="ap-continue" type="button" @click="resume">
        <span class="ap-continue-play">▶</span>
        <span class="ap-continue-main">
          <span class="ap-continue-label">继续上次阅读</span>
          <span class="ap-continue-meta">
            {{ lastTitle }} · 已读 {{ last.pct }}%<template v-if="lastWhen"> · {{ lastWhen }}</template>
          </span>
        </span>
        <span class="ap-continue-arrow">→</span>
      </button>
      <a v-else class="ap-continue is-empty" href="/ch01.html">
        <span class="ap-continue-play">▶</span>
        <span class="ap-continue-main">
          <span class="ap-continue-label">开始阅读</span>
          <span class="ap-continue-meta">还没有阅读记录，从第 1 章开始</span>
        </span>
        <span class="ap-continue-arrow">→</span>
      </a>
    </div>

    <div class="ap-chapters">
      <a
        v-for="(c, i) in CHAPTERS"
        :key="c.id"
        :href="`/${c.id}.html`"
        class="ap-chapter"
        :class="{ 'is-done': done.includes(c.id), 'is-last': lastId === c.id }"
        :title="lastId === c.id ? '上次读到这里' : ''"
      >
        <span class="ap-dot">{{ done.includes(c.id) ? '●' : '○' }}</span>
        <span class="ap-num">{{ i }}</span>
        <span class="ap-name">{{ c.name }}</span>
        <span v-if="lastId === c.id" class="ap-last-tag">上次</span>
      </a>
    </div>

    <div class="ap-badges">
      <span class="ap-badge" :class="{ 'is-on': badgeOne }">🏅 入门者（主线前 3 章）</span>
      <span class="ap-badge" :class="{ 'is-on': badgeTwo }">🔧 实操派（主线后半程）</span>
      <span class="ap-badge" :class="{ 'is-on': badgeAll }">🛡️ 通关（主线读完）</span>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import META from '../data/chapter-meta.json'
import ROUTES from '../data/routes.json'

// min = 该章开头「预计阅读 X 分钟」的值（由 scripts/update-meta.py 生成，此处为快照）
const CHAPTERS = [
  { id: 'ch00', name: '学习地图' },
  { id: 'ch01', name: 'AI 原理' },
  { id: 'ch02', name: '发展史' },
  { id: 'ch03', name: '产品全景' },
  { id: 'ch04', name: '上手使用' },
  { id: 'ch05', name: 'API 成本' },
  { id: 'ch06', name: '本地部署' },
  { id: 'ch07', name: '智能体' },
  { id: 'ch08', name: '逆向安全' },
  { id: 'ch09', name: '变现' },
  { id: 'ch10', name: '工程进阶' },
  { id: 'ch11', name: '硬核进阶' },
  { id: 'ch12', name: '附录' }
]

const withMin = CHAPTERS.map((c) => ({ ...c, min: (META as any)[c.id]?.min ?? 0 }))
const KEY = 'aiph:read'
const LAST_KEY = 'aiph:last'
const total = CHAPTERS.length
const done = ref<string[]>([])

interface LastRead {
  path: string
  title: string
  pct: number
  anchor: string
  ts: number
}

const last = ref<LastRead | null>(null)

function sync() {
  try {
    const raw = JSON.parse(localStorage.getItem(KEY) || '[]')
    done.value = Array.isArray(raw) ? raw : []
  } catch {
    done.value = []
  }
}

function syncLast() {
  try {
    const raw = JSON.parse(localStorage.getItem(LAST_KEY) || 'null')
    if (
      raw &&
      typeof raw.path === 'string' &&
      typeof raw.pct === 'number' &&
      Number.isFinite(raw.pct) &&
      /^\/ch\d\d/.test(raw.path)
    ) {
      last.value = {
        path: raw.path,
        title: typeof raw.title === 'string' ? raw.title : '',
        pct: Math.max(0, Math.min(100, Math.round(raw.pct))),
        anchor: typeof raw.anchor === 'string' ? raw.anchor : '',
        ts: typeof raw.ts === 'number' ? raw.ts : 0
      }
    } else {
      last.value = null
    }
  } catch {
    last.value = null
  }
}

onMounted(() => {
  sync()
  syncLast()
  syncRoute()
  window.addEventListener('aiph:update', sync)
  window.addEventListener('aiph:update', syncLast)
  window.addEventListener('aiph:route', syncRoute)
  window.addEventListener('storage', sync)
  window.addEventListener('storage', syncLast)
  window.addEventListener('storage', syncRoute)
})
onUnmounted(() => {
  window.removeEventListener('aiph:update', sync)
  window.removeEventListener('aiph:update', syncLast)
  window.removeEventListener('aiph:route', syncRoute)
  window.removeEventListener('storage', sync)
  window.removeEventListener('storage', syncLast)
  window.removeEventListener('storage', syncRoute)
})

const pct = computed(() => Math.round((done.value.length / total) * 100))

// 路线进度：按当前学习路线的主线章节算，不再用“读完 13 章”当唯一标准
const routeId = ref('')
const route = computed(() => ROUTES.routes.find((r: any) => r.id === routeId.value) || null)
const routeDone = computed(() => route.value
  ? route.value.chapters.filter((id: string) => done.value.includes(id)).length
  : 0)
const routeTotal = computed(() => route.value ? route.value.chapters.length : 0)
const routePct = computed(() => routeTotal.value
  ? Math.round((routeDone.value / routeTotal.value) * 100)
  : 0)

function syncRoute() {
  try {
    const saved = localStorage.getItem('aiph:route') || ''
    routeId.value = ROUTES.routes.some((r: any) => r.id === saved) ? saved : ''
  } catch {
    routeId.value = ''
  }
}

// 按路线解锁：入门靠主线前 3 章，实操靠后半程，通关看整个主线
const badgeOne = computed(() => {
  const list = route.value ? route.value.chapters : CHAPTERS.map((c) => c.id)
  const first = list.slice(0, 3)
  return first.length > 0 && first.every((id) => done.value.includes(id))
})
const badgeTwo = computed(() => {
  const list = route.value
    ? route.value.chapters
    : CHAPTERS.map((c) => c.id)
  const tail = list.slice(Math.min(3, list.length))
  return tail.length > 0 && tail.every((id) => done.value.includes(id))
})
const badgeAll = computed(() => route.value
  ? routeDone.value === routeTotal.value
  : done.value.includes('ch12') && done.value.length >= total)

// 剩余时长：未读章节的分钟数之和，超过 60 分钟换成"X 小时 Y 分"
const remainText = computed(() => {
  const left = withMin.filter((c) => !done.value.includes(c.id)).reduce((n, c) => n + c.min, 0)
  if (left <= 0) return '已全部读完'
  if (left < 60) return `${left} 分钟`
  const h = Math.floor(left / 60)
  const m = left % 60
  return m ? `${h} 小时 ${m} 分` : `${h} 小时`
})

/* ---------- 续读 ---------- */
const lastId = computed(() => {
  if (!last.value) return ''
  const m = /^\/?(ch\d\d)(?:\.html)?$/.exec(last.value.path)
  return m ? m[1] : ''
})

const lastTitle = computed(() => {
  if (!last.value) return ''
  if (last.value.title) return last.value.title
  const idx = CHAPTERS.findIndex((c) => c.id === lastId.value)
  return idx >= 0 ? `第 ${idx} 章 ${CHAPTERS[idx].name}` : last.value.path
})

const lastWhen = computed(() => {
  if (!last.value || !last.value.ts) return ''
  const d = new Date(last.value.ts)
  if (Number.isNaN(d.getTime())) return ''
  const pad = (n: number) => String(n).padStart(2, '0')
  const hm = `${pad(d.getHours())}:${pad(d.getMinutes())}`
  return d.getFullYear() === new Date().getFullYear()
    ? `${pad(d.getMonth() + 1)}-${pad(d.getDate())} ${hm}`
    : `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())} ${hm}`
})

function resume() {
  if (!last.value) return
  const base = last.value.path.replace(/\.html$/, '') + '.html'
  // 优先用标题锚点定位到具体段落；没有锚点则用滚动百分比兜底
  if (last.value.anchor) {
    location.href = `${base}#${encodeURIComponent(last.value.anchor)}`
    return
  }
  try {
    sessionStorage.setItem(
      'aiph:restore',
      JSON.stringify({ path: last.value.path, pct: last.value.pct })
    )
  } catch {
    /* 忽略 */
  }
  location.href = base
}
</script>
