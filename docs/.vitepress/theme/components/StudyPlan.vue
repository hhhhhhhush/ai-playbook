<template>
  <div class="ap-plan">
    <div class="ap-plan-head">
      📅 按你的时间，排一张具体日程表
      <span class="ap-plan-sub">全书 13 章 · 合计 {{ totalMin }} 分钟</span>
    </div>

    <div class="ap-plan-step">
      <span class="ap-plan-label">每天能读</span>
      <div class="ap-choices">
        <button
          v-for="o in OPTS"
          :key="o"
          class="ap-chip"
          :class="{ 'is-sel': perDay === o }"
          @click="perDay = o"
        >
          {{ o }} 分钟
        </button>
      </div>
    </div>

    <div v-if="perDay" class="ap-plan-out">
      <div class="ap-plan-sum">
        共需 <b>{{ days }}</b> 天（{{ weeksText }}）· 按今天开始，预计
        <b>{{ finishDate }}</b> 读完
      </div>

      <table class="ap-plan-table">
        <thead>
          <tr><th>周</th><th>读哪几章</th><th>合计</th></tr>
        </thead>
        <tbody>
          <tr v-for="w in weeks" :key="w.n">
            <td class="ap-plan-wk">第 {{ w.n }} 周</td>
            <td>
              <a v-for="c in w.items" :key="c.id" :href="`/${c.id}.html`" class="ap-plan-link">
                {{ c.name }}<em>{{ c.min }}′</em>
              </a>
            </td>
            <td class="ap-plan-sum2">{{ w.min }}′</td>
          </tr>
        </tbody>
      </table>

      <p class="ap-plan-tip">
        提示：不用按顺序死磕。<strong>卡住了就跳</strong>——每章都是独立的，第 5 章读不下去先跳到第 9 章也成立。
        本表按“纯阅读分钟数”排周，未含 Lab 动手时间；周合计可能略高于每周上限，因为按“读完该章的时刻”归周，不是严格日历。
      </p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import META from '../data/chapter-meta.json'

const CH = [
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

const CH2 = CH.map((c) => ({ ...c, min: (META as any)[c.id]?.min ?? 0 }))
const OPTS = [15, 30, 45, 60, 90]
const perDay = ref<number | null>(null)
const totalMin = CH2.reduce((n, c) => n + c.min, 0)

const days = computed(() => (perDay.value ? Math.ceil(totalMin / perDay.value) : 0))
const weeksText = computed(() => {
  const d = days.value
  if (!d) return ''
  const w = d / 7
  return w < 1 ? '不到 1 周' : `约 ${w.toFixed(1)} 周`
})

const finishDate = computed(() => {
  if (!days.value) return ''
  const d = new Date()
  d.setDate(d.getDate() + days.value - 1)
  return `${d.getFullYear()} 年 ${d.getMonth() + 1} 月 ${d.getDate()} 日`
})

// 把章节按"累计分钟 ÷ 每日容量"分配到周
const weeks = computed(() => {
  if (!perDay.value) return []
  const out: { n: number; items: typeof CH; min: number }[] = []
  let acc = 0
  for (const c of CH2) {
    const weekIdx = Math.floor((acc + c.min - 1) / (perDay.value * 7)) // 按"读完该章的时刻"归周
    acc += c.min
    let w = out.find((x) => x.n === weekIdx + 1)
    if (!w) {
      w = { n: weekIdx + 1, items: [], min: 0 }
      out.push(w)
    }
    w.items.push(c)
    w.min += c.min
  }
  return out
})
</script>

<style scoped>
.ap-plan {
  margin: 22px 0;
  padding: 16px 18px;
  border: 1px solid var(--vp-c-divider);
  border-radius: 12px;
  background: var(--vp-c-bg-soft, var(--vp-c-bg-alt));
}

.ap-plan-head {
  font-size: 15px;
  font-weight: 700;
  margin-bottom: 4px;
}

.ap-plan-sub {
  display: block;
  margin-top: 3px;
  font-size: 12px;
  font-weight: 400;
  opacity: 0.6;
}

.ap-plan-step {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 10px;
  margin: 12px 0;
}

.ap-plan-label {
  font-size: 13px;
  opacity: 0.7;
}

.ap-choices {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.ap-chip {
  padding: 4px 12px;
  border: 1px solid var(--vp-c-divider);
  border-radius: 999px;
  font-size: 13px;
  background: var(--vp-c-bg);
  cursor: pointer;
  transition: all 0.15s ease;
  color: var(--vp-c-text-2);
}

.ap-chip:hover {
  border-color: var(--vp-c-brand-1, #3451b2);
  color: var(--vp-c-brand-1, #3451b2);
}

.ap-chip.is-sel {
  background: var(--vp-c-brand-1, #3451b2);
  border-color: var(--vp-c-brand-1, #3451b2);
  color: #fff;
}

.ap-plan-sum {
  font-size: 13.5px;
  margin: 10px 0 12px;
  line-height: 1.7;
}

.ap-plan-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 13px;
  display: table;
}

.ap-plan-table th,
.ap-plan-table td {
  padding: 7px 8px;
  border-bottom: 1px solid var(--vp-c-divider);
  text-align: left;
  vertical-align: top;
}

.ap-plan-wk {
  white-space: nowrap;
  opacity: 0.75;
}

.ap-plan-link {
  display: inline-block;
  margin: 0 8px 4px 0;
  color: var(--vp-c-text-1);
  text-decoration: none;
  border-bottom: 1px dashed var(--vp-c-divider);
}

.ap-plan-link:hover {
  color: var(--vp-c-brand-1, #3451b2);
  border-color: var(--vp-c-brand-1, #3451b2);
}

.ap-plan-link em {
  font-style: normal;
  font-size: 11px;
  opacity: 0.55;
  margin-left: 2px;
}

.ap-plan-sum2 {
  white-space: nowrap;
  opacity: 0.7;
  text-align: right;
}

.ap-plan-tip {
  margin: 12px 0 0;
  font-size: 12.5px;
  opacity: 0.7;
  line-height: 1.7;
}

@media (max-width: 640px) {
  .ap-plan {
    padding: 13px;
  }
  .ap-plan-table th:nth-child(3),
  .ap-plan-table td:nth-child(3) {
    display: none;
  }
}
</style>
