<template>
  <div class="ap-progress">
    <div class="ap-progress-head">
      <span class="ap-progress-title">📊 我的学习进度</span>
      <span class="ap-progress-stat">
        已读 {{ done.length }} / {{ total }} 章（{{ pct }}%）· 约剩 {{ remainText }} · 数据只存你的浏览器
      </span>
    </div>

    <div class="ap-bar"><div class="ap-bar-fill" :style="{ width: pct + '%' }"></div></div>

    <div class="ap-chapters">
      <a
        v-for="(c, i) in CHAPTERS"
        :key="c.id"
        :href="`/${c.id}.html`"
        class="ap-chapter"
        :class="{ 'is-done': done.includes(c.id) }"
      >
        <span class="ap-dot">{{ done.includes(c.id) ? '●' : '○' }}</span>
        <span class="ap-num">{{ i }}</span>
        <span class="ap-name">{{ c.name }}</span>
      </a>
    </div>

    <div class="ap-badges">
      <span class="ap-badge" :class="{ 'is-on': done.length >= 3 }">🏅 入门者（3 章）</span>
      <span class="ap-badge" :class="{ 'is-on': done.length >= 7 }">🔧 实操派（7 章）</span>
      <span class="ap-badge" :class="{ 'is-on': done.length >= 13 }">🛡️ 全通（13 章）</span>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import META from '../data/chapter-meta.json'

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
const total = CHAPTERS.length
const done = ref<string[]>([])

function sync() {
  try {
    const raw = JSON.parse(localStorage.getItem(KEY) || '[]')
    done.value = Array.isArray(raw) ? raw : []
  } catch {
    done.value = []
  }
}

onMounted(() => {
  sync()
  window.addEventListener('aiph:update', sync)
  window.addEventListener('storage', sync)
})

const pct = computed(() => Math.round((done.value.length / total) * 100))

// 剩余时长：未读章节的分钟数之和，超过 60 分钟换成"X 小时 Y 分"
const remainText = computed(() => {
  const left = withMin.filter((c) => !done.value.includes(c.id)).reduce((n, c) => n + c.min, 0)
  if (left <= 0) return '已全部读完'
  if (left < 60) return `${left} 分钟`
  const h = Math.floor(left / 60)
  const m = left % 60
  return m ? `${h} 小时 ${m} 分` : `${h} 小时`
})
</script>
