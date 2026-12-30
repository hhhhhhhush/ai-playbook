<template>
  <div class="ap-picker">
    <div class="ap-picker-head">🧭 不知道从哪开始？点两下，给你排一条路</div>

    <div class="ap-step">
      <span class="ap-step-label">① 你是谁</span>
      <div class="ap-choices">
        <button
          v-for="w in WHO" :key="w.id" class="ap-choice"
          :class="{ 'is-sel': who === w.id }" @click="pickWho(w.id)"
        >{{ w.label }}</button>
      </div>
    </div>

    <div class="ap-step">
      <span class="ap-step-label">② 每周能花多久</span>
      <div class="ap-choices">
        <button
          v-for="t in TIME" :key="t.k" class="ap-choice"
          :class="{ 'is-sel': time === t.k }" @click="time = t.k"
        >{{ t.label }}</button>
      </div>
    </div>

    <div v-if="result" class="ap-result">
      <div class="ap-result-title">
        {{ result.name }} · 纯阅读约 {{ result.hours }} 小时 · 按你每周 {{ result.perWeek }} 小时，约 {{ result.weeks }} 周读完
      </div>

      <div class="ap-stage">
        <div class="ap-stage-head">
          <span class="ap-stage-no">1</span>
          <span class="ap-stage-name">主线顺序</span>
          <span class="ap-stage-week">≈{{ result.weeks }} 周</span>
        </div>
        <div class="ap-stage-desc">{{ result.note }}</div>
        <div class="ap-stage-chapters">
          <a
            v-for="id in result.chapters" :key="id"
            :href="`/${id}.html`"
            class="ap-chip"
            :class="{ 'is-read': read.includes(id) }"
          ><span class="ap-chip-mark">{{ read.includes(id) ? '✓' : '○' }}</span>{{ MAP[id] }}</a>
        </div>
        <div v-if="result.optional.length" class="ap-stage-desc">
          选读：<template v-for="(id, i) in result.optional" :key="id">
            <a :href="`/${id}.html`" class="ap-opt-link">{{ MAP[id] }}</a><template v-if="i < result.optional.length - 1">、</template>
          </template>
        </div>
        <div v-if="result.skip.length" class="ap-stage-desc">
          先跳过：{{ result.skip.map((id) => MAP[id]).join('、') }}
        </div>
      </div>

      <div class="ap-hint">{{ result.hint }}</div>
    </div>
    <div v-else class="ap-hint ap-hint-idle">上面选两个，路径就出来了 👆</div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import ROUTES from '../data/routes.json'
import META from '../data/chapter-meta.json'

const WHO = ROUTES.routes.map((r: any) => ({
  id: r.id,
  label: r.name,
  who: r.who
}))

const TIME = [
  { k: 'low', label: '每周 2 小时', h: 2 },
  { k: 'mid', label: '每周 5 小时', h: 5 },
  { k: 'high', label: '每周 10 小时+', h: 10 }
]

const MAP: Record<string, string> = {
  ch00: '0 学习地图', ch01: '1 AI 原理', ch02: '2 发展史',
  ch03: '3 产品全景', ch04: '4 上手使用', ch05: '5 API 成本',
  ch06: '6 本地部署', ch07: '7 智能体', ch08: '8 逆向安全',
  ch09: '9 变现', ch10: '10 工程进阶', ch11: '11 硬核进阶', ch12: '12 附录'
}

function minutesOf(ids: string[]) {
  return ids.reduce((n, id) => n + ((META as any)[id]?.min ?? 0), 0)
}

const who = ref('')
const time = ref('')
const read = ref<string[]>([])

function syncRead() {
  try {
    const raw = JSON.parse(localStorage.getItem('aiph:read') || '[]')
    read.value = Array.isArray(raw) ? raw : []
  } catch {
    read.value = []
  }
}

function pickWho(id: string) {
  who.value = id
  try {
    localStorage.setItem('aiph:route', id)
    window.dispatchEvent(new Event('aiph:route'))
  } catch {
    /* 忽略 */
  }
}

onMounted(() => {
  syncRead()
  window.addEventListener('aiph:update', syncRead)
  window.addEventListener('storage', syncRead)
  // 记住上次选的路线
  try {
    const saved = localStorage.getItem('aiph:route')
    if (saved && WHO.some((w: any) => w.id === saved)) who.value = saved
  } catch {
    /* 忽略 */
  }
})
onUnmounted(() => {
  window.removeEventListener('aiph:update', syncRead)
  window.removeEventListener('storage', syncRead)
})

const result = computed(() => {
  const route = ROUTES.routes.find((r: any) => r.id === who.value)
  if (!route || !time.value) return null
  const perWeek = TIME.find((t) => t.k === time.value)!.h
  const minutes = minutesOf(route.chapters)
  const hours = Math.round((minutes / 60) * 10) / 10
  const weeks = Math.round((minutes / 60 / perWeek) * 10) / 10
  return {
    name: route.name,
    chapters: route.chapters,
    optional: route.optional || [],
    skip: route.skip || [],
    note: route.note,
    hours,
    perWeek,
    weeks,
    hint: '不用纠结选哪条。先把第 1 章读起来，读完你自己就知道缺什么了。'
  }
})
</script>
