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
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRoute } from 'vitepress'

const route = useRoute()
const KEY = 'aiph:last'

const pct = ref(0)
const last = ref<{ path: string; title: string; pct: number; ts: number } | null>(null)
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
      JSON.stringify({ path: route.path, title, pct: pct.value, ts: Date.now() })
    )
  } catch {
    /* 存储满了就忽略，不影响阅读 */
  }
}

function resume() {
  if (!last.value) return
  // 用 sessionStorage 传递"要恢复到的位置"，落地页读到后滚动
  try {
    sessionStorage.setItem('aiph:restore', String(last.value.pct))
  } catch {
    /* 忽略 */
  }
  location.href = last.value.path.replace(/\.html$/, '') + '.html'
}

let raf = 0
function handler() {
  if (raf) return
  raf = requestAnimationFrame(() => {
    raf = 0
    onScroll()
  })
}

onMounted(() => {
  readLast()
  onScroll()
  window.addEventListener('scroll', handler, { passive: true })
  window.addEventListener('aiph:update', readLast)

  // 如果是从"续读"跳过来的，恢复到上次的位置
  try {
    const restore = sessionStorage.getItem('aiph:restore')
    if (restore) {
      sessionStorage.removeItem('aiph:restore')
      const target = Math.max(0, Math.min(100, Number(restore) || 0))
      setTimeout(() => {
        const el = document.documentElement
        const max = el.scrollHeight - el.clientHeight
        if (max > 0) window.scrollTo({ top: (target / 100) * max, behavior: 'smooth' })
      }, 400)
    }
  } catch {
    /* 忽略 */
  }
})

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
