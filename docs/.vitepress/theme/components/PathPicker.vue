<template>
  <div class="ap-picker">
    <div class="ap-picker-head">🧭 不知道从哪开始？点两下，给你排一条路</div>

    <div class="ap-step">
      <span class="ap-step-label">① 你是谁</span>
      <div class="ap-choices">
        <button
          v-for="w in WHO"
          :key="w.k"
          class="ap-choice"
          :class="{ 'is-sel': who === w.k }"
          @click="who = w.k"
        >{{ w.label }}</button>
      </div>
    </div>

    <div class="ap-step">
      <span class="ap-step-label">② 每周能花多久</span>
      <div class="ap-choices">
        <button
          v-for="t in TIME"
          :key="t.k"
          class="ap-choice"
          :class="{ 'is-sel': time === t.k }"
          @click="time = t.k"
        >{{ t.label }}</button>
      </div>
    </div>

    <div v-if="result" class="ap-result">
      <div class="ap-result-title">给你排的路线 · 共 {{ result.path.length }} 站 · 约 {{ result.weeks }} 周</div>
      <div class="ap-path">
        <template v-for="(s, i) in result.path" :key="s.id">
          <a :href="`/${s.id}.html`" class="ap-node">{{ s.name }}</a>
          <span v-if="i < result.path.length - 1" class="ap-arrow">→</span>
        </template>
      </div>
      <div class="ap-hint">{{ result.hint }}</div>
    </div>
    <div v-else class="ap-hint ap-hint-idle">上面选两个，路径就出来了 👆</div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'

const WHO = [
  { k: 'zero', label: '完全零基础，只想搞懂 AI' },
  { k: 'code', label: '会点代码，想做出东西' },
  { k: 'money', label: '想用 AI 接单 / 变现' }
]

const TIME = [
  { k: 'low', label: '每周 2 小时' },
  { k: 'mid', label: '每周 5 小时' },
  { k: 'high', label: '每周 10 小时+' }
]

const MAP: Record<string, string> = {
  ch00: '0 学习地图',
  ch01: '1 AI 原理',
  ch02: '2 发展史',
  ch03: '3 产品全景',
  ch04: '4 上手使用',
  ch05: '5 API 成本',
  ch06: '6 本地部署',
  ch07: '7 智能体',
  ch08: '8 逆向安全',
  ch09: '9 变现',
  ch10: '10 工程进阶',
  ch11: '11 硬核进阶',
  ch12: '12 附录'
}

/* 每条路线按章节号递增排列，别再追加到尾部 */
const ROUTES: Record<string, string[]> = {
  'zero-low': ['ch00', 'ch01', 'ch02', 'ch03', 'ch04'],
  'zero-mid': ['ch00', 'ch01', 'ch02', 'ch03', 'ch04', 'ch09'],
  'zero-high': ['ch00', 'ch01', 'ch02', 'ch03', 'ch04', 'ch05', 'ch07', 'ch09'],

  'code-low': ['ch00', 'ch01', 'ch04', 'ch05'],
  'code-mid': ['ch00', 'ch01', 'ch04', 'ch05', 'ch06', 'ch07'],
  'code-high': ['ch00', 'ch01', 'ch04', 'ch05', 'ch06', 'ch07', 'ch08', 'ch10'],

  'money-low': ['ch00', 'ch01', 'ch03', 'ch04'],
  'money-mid': ['ch00', 'ch01', 'ch03', 'ch04', 'ch05', 'ch09'],
  'money-high': ['ch00', 'ch01', 'ch03', 'ch04', 'ch05', 'ch07', 'ch09', 'ch11']
}

const HINTS: Record<string, string> = {
  zero: '零基础路线：先建认知，再动手。第 8、11 章是深水区，先跳过。',
  code: '技术路线：直接奔着「能造东西」去。第 5 章管成本，第 6、7、10 章管动手。',
  money: '接单路线：先看懂产品和需求，再补报价与交付，最后用第 11 章拉开差距。'
}

const PACE: Record<string, string> = {
  low: '每周 2 小时的节奏，别贪快，一站一站来。',
  mid: '每周 5 小时，八周左右能走完全程。',
  high: '每周 10 小时以上，四到六周就能走完并做完 Lab。'
}

const who = ref('')
const time = ref('')

const result = computed(() => {
  if (!who.value || !time.value) return null
  const ids = ROUTES[`${who.value}-${time.value}`] || []
  const weeks = time.value === 'low' ? ids.length * 3 : time.value === 'mid' ? ids.length * 1.4 : ids.length
  return {
    path: ids.map((id) => ({ id, name: MAP[id] })),
    weeks: Math.round(weeks),
    hint: HINTS[who.value] + ' ' + PACE[time.value]
  }
})
</script>
