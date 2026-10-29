<template>
  <div class="ap-picker">
    <div class="ap-picker-head">🧭 不知道从哪开始？点两下，给你排一条路</div>

    <div class="ap-step">
      <span class="ap-step-label">① 你是谁</span>
      <div class="ap-choices">
        <button
          v-for="w in WHO" :key="w.k" class="ap-choice"
          :class="{ 'is-sel': who === w.k }" @click="who = w.k"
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
        共 {{ result.hours }} 小时 · 按你现在的时间，约 {{ result.weeks }} 周走完
      </div>

      <div v-for="(st, si) in result.stages" :key="si" class="ap-stage">
        <div class="ap-stage-head">
          <span class="ap-stage-no">{{ si + 1 }}</span>
          <span class="ap-stage-name">{{ st.name }}</span>
          <span class="ap-stage-week">≈{{ st.weeks }} 周</span>
        </div>
        <div class="ap-stage-desc">{{ st.desc }}</div>
        <div class="ap-stage-chapters">
          <a
            v-for="id in st.ids" :key="id"
            :href="`/${id}.html`"
            class="ap-chip"
            :class="{ 'is-read': read.includes(id) }"
          ><span class="ap-chip-mark">{{ read.includes(id) ? '✓' : '○' }}</span>{{ MAP[id] }}</a>
        </div>
      </div>

      <div class="ap-hint">{{ result.hint }}</div>
    </div>
    <div v-else class="ap-hint ap-hint-idle">上面选两个，路径就出来了 👆</div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'

const WHO = [
  { k: 'zero', label: '完全零基础，只想搞懂 AI' },
  { k: 'code', label: '会点代码，想做出东西' },
  { k: 'money', label: '想用 AI 接单 / 变现' }
]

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

// 每章平均投入小时数（含做 Lab）
const HOURS_PER_CHAPTER = 1.2

type Stage = { name: string; desc: string; ids: string[] }

const STAGES: Record<string, Stage[]> = {
  zero: [
    { name: '打地基', desc: '先搞懂 AI 是什么、怎么来的，别急着动手装东西', ids: ['ch00', 'ch01', 'ch02'] },
    { name: '学会用', desc: '认清工具有哪些，学会把问题问对、把自己的资料喂给它', ids: ['ch03', 'ch04'] },
    { name: '算清钱', desc: '搞懂 token 怎么烧钱、中转站怎么坑人，别当冤大头', ids: ['ch05'] },
    { name: '知道钱在哪', desc: '看清哪些钱能挣、哪些是坑，先建立判断力再谈变现', ids: ['ch09'] }
  ],
  code: [
    { name: '打地基', desc: '原理过一遍就够，重点搞懂 token、上下文、幻觉这几件事', ids: ['ch00', 'ch01'] },
    { name: '上手做', desc: '提示词、知识库、成本控制——这三样决定你能不能做出东西', ids: ['ch04', 'ch05'] },
    { name: '本地跑', desc: '把模型装进自己电脑，数据不出门，批量任务省钱', ids: ['ch06'] },
    { name: '造智能体', desc: '从会用一个到会写一个，这是技术路线真正的分水岭', ids: ['ch07', 'ch10'] },
    { name: '深水区', desc: '逆向与安全，看懂黑盒，和只会调 API 的人拉开差距', ids: ['ch08', 'ch11'] }
  ],
  money: [
    { name: '打地基', desc: '原理够用就行，不用深究，能跟客户讲明白就成', ids: ['ch00', 'ch01'] },
    { name: '看清盘', desc: '工具全景走一遍，知道自己能卖什么、别人在卖什么', ids: ['ch03'] },
    { name: '会交付', desc: '能做出东西、算得清成本，这才能报价', ids: ['ch04', 'ch05'] },
    { name: '能接单', desc: '需求在哪、怎么定价、怎么收定金、哪些钱不能碰', ids: ['ch09'] },
    { name: '拉差距', desc: '智能体 + 硬核技术，让你从"会用 AI 的"变成"能做别人做不了的"', ids: ['ch07', 'ch11'] }
  ]
}

const HINTS: Record<string, string> = {
  zero: '零基础这条路先把认知建起来，别一上来就啃第 8、11 章，容易劝退。',
  code: '技术路线直接奔着"能造东西"去，前面别恋战，第 7、10 章才是重点。',
  money: '接单路线先建立判断力——看清哪些钱能碰，比学会十个工具更值钱。'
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

onMounted(() => {
  syncRead()
  window.addEventListener('aiph:update', syncRead)
  window.addEventListener('storage', syncRead)
})
onUnmounted(() => {
  window.removeEventListener('aiph:update', syncRead)
  window.removeEventListener('storage', syncRead)
})

const result = computed(() => {
  if (!who.value || !time.value) return null
  const perWeek = TIME.find((t) => t.k === time.value)!.h
  const stages = STAGES[who.value] || []
  const totalChapters = stages.reduce((n, s) => n + s.ids.length, 0)
  const hours = Math.round(totalChapters * HOURS_PER_CHAPTER * 10) / 10
  const withWeeks = stages.map((s) => ({
    ...s,
    weeks: Math.round((s.ids.length * HOURS_PER_CHAPTER / perWeek) * 10) / 10
  }))
  return {
    stages: withWeeks,
    hours,
    weeks: Math.round((hours / perWeek) * 10) / 10,
    hint: HINTS[who.value]
  }
})
</script>
