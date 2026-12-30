<template>
  <div>
    <!-- 顶部细进度线：只在章节页出现 -->
    <div v-if="isChapter" class="ap-readline" :style="{ width: pct + '%' }"></div>

    <!-- 右下续读气泡：上次读的不是当前页时出现 -->
    <button v-if="showResume" class="ap-resume" @click="resume">
      <span class="ap-resume-icon">↻</span>
      <span class="ap-resume-text">
        继续上次：{{ last.title }}
        <em>{{ last.pct }}%</em>
      </span>
    </button>
    <span v-if="isChapter" class="ap-readpct">{{ pct }}%</span>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted, watch } from 'vue'
import { useRoute } from 'vitepress'

const route = useRoute()
const KEY = 'aiph:last'
const RESTORE_KEY = 'aiph:restore'

const pct = ref(0)
const last = ref<{ path: string; title: string; pct: number; anchor?: string; ts: number } | null>(
  null
)
let writeAt = 0

const isChapter = computed(() => /^\/ch\d\d/.test(route.path))
const showResume = computed(
  () => isChapter.value && !!last.value && last.value.path !== route.path && last.value.pct > 3
)

function readLast() {
  try {
    const raw = JSON.parse(localStorage.getItem(KEY) || 'null')
    if (raw && typeof raw.path === 'string' && typeof raw.pct === 'number') last.value = raw
  } catch {
    last.value = null
  }
}

/** 取视口上方最近的标题锚点，作为"读到哪一段"的定位依据 */
function currentAnchor(): string {
  const headings = document.querySelectorAll<HTMLElement>('.vp-doc h2[id], .vp-doc h3[id]')
  if (!headings.length) return ''
  const line = 120
  let anchor = ''
  for (const h of headings) {
    if (h.getBoundingClientRect().top <= line) anchor = h.id
    else break
  }
  return anchor
}

function onScroll() {
  const el = document.documentElement
  const max = el.scrollHeight - el.clientHeight
  pct.value = max > 0 ? Math.min(100, Math.round((el.scrollTop / max) * 100)) : 100

  // 节流：每 2 秒最多写一次
  if (!isChapter.value || Date.now() - writeAt < 2000) return
  writeAt = Date.now()
  const title = document.title.split('|')[0].trim()
  try {
    localStorage.setItem(
      KEY,
      JSON.stringify({
        path: route.path,
        title,
        pct: pct.value,
        anchor: currentAnchor(),
        ts: Date.now()
      })
    )
  } catch {
    /* 存储满了就忽略，不影响阅读 */
  }
}

function resume() {
  if (!last.value) return
  const base = last.value.path.replace(/\.html$/, '') + '.html'
  // 优先用标题锚点定位到具体段落
  if (last.value.anchor) {
    location.href = `${base}#${encodeURIComponent(last.value.anchor)}`
    return
  }
  // 没有锚点则用百分比兜底
  try {
    sessionStorage.setItem(
      RESTORE_KEY,
      JSON.stringify({ path: last.value.path, pct: last.value.pct })
    )
  } catch {
    /* 忽略 */
  }
  location.href = base
}

let raf = 0
function handler() {
  if (raf) return
  raf = requestAnimationFrame(() => {
    raf = 0
    onScroll()
  })
}

/** 从"续读"跳过来时，按百分比兜底恢复位置（有锚点的由浏览器直接滚到标题） */
function restoreByPct() {
  let pctTarget: number | null = null
  try {
    const raw = sessionStorage.getItem(RESTORE_KEY)
    if (!raw) return
    sessionStorage.removeItem(RESTORE_KEY)
    if (raw.startsWith('{')) {
      const parsed = JSON.parse(raw)
      if (parsed && parsed.path === route.path && typeof parsed.pct === 'number') {
        pctTarget = parsed.pct
      }
    } else {
      pctTarget = Number(raw)
    }
  } catch {
    pctTarget = null
  }
  if (pctTarget == null || Number.isNaN(pctTarget)) return
  const target = Math.max(0, Math.min(100, pctTarget))
  setTimeout(() => {
    const el = document.documentElement
    const max = el.scrollHeight - el.clientHeight
    if (max > 0) window.scrollTo({ top: (target / 100) * max, behavior: 'auto' })
  }, 400)
}

onMounted(() => {
  readLast()
  onScroll()
  window.addEventListener('scroll', handler, { passive: true })
  window.addEventListener('aiph:update', readLast)
  restoreByPct()
})

// VitePress 是 SPA：同标签页内切换章节不会重新挂载组件
watch(
  () => route.path,
  () => {
    readLast()
    pct.value = 0
    restoreByPct()
  }
)

onUnmounted(() => {
  window.removeEventListener('scroll', handler)
  if (raf) cancelAnimationFrame(raf)
})
</script>

<style scoped>
.ap-readline {
  position: fixed;
  top: 0;
  left: 0;
  height: 2px;
  background: var(--vp-c-brand-1, #3451b2);
  z-index: 60;
  transition: width 0.1s linear;
  pointer-events: none;
}

.ap-readpct {
  position: fixed;
  top: 4px;
  right: 16px;
  z-index: 61;
  padding: 1px 6px;
  border-radius: 99px;
  background: var(--vp-c-bg, #fff);
  border: 1px solid var(--vp-c-divider);
  font-size: 10px;
  line-height: 16px;
  color: var(--vp-c-text-2);
  font-variant-numeric: tabular-nums;
  pointer-events: none;
}

.ap-resume {
  position: fixed;
  right: 20px;
  bottom: 24px;
  z-index: 55;
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 10px 14px;
  max-width: 280px;
  border: 1px solid var(--vp-c-divider);
  border-radius: 999px;
  background: var(--vp-c-bg-elv, var(--vp-c-bg));
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.12);
  cursor: pointer;
  font-size: 13px;
  color: var(--vp-c-text-1);
  transition: transform 0.15s ease, box-shadow 0.15s ease;
}

.ap-resume:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.16);
}

.ap-resume-icon {
  font-size: 15px;
  color: var(--vp-c-brand-1, #3451b2);
}

.ap-resume-text em {
  font-style: normal;
  opacity: 0.6;
  margin-left: 2px;
}

@media (max-width: 640px) {
  .ap-resume {
    right: 12px;
    bottom: 16px;
    max-width: 220px;
    font-size: 12px;
  }
}
</style>
