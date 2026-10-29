<template>
  <div v-if="items.length" class="ap-quiz">
    <div class="ap-quiz-title">📝 本章小测验（{{ items.length }} 题）</div>

    <div v-for="(it, qi) in items" :key="qi" class="ap-quiz-item">
      <p class="ap-q">{{ it.q }}</p>
      <button
        v-for="(o, oi) in it.opts"
        :key="oi"
        class="ap-opt"
        :class="cls(qi, oi)"
        @click="pick(qi, oi)"
      >{{ o }}</button>
      <p v-if="picked[qi] !== undefined" class="ap-fb" :class="fbClass(qi)">
        {{ feedback(qi, it) }}
      </p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { useData } from 'vitepress'
import QUIZ from '../data/quiz.json'

type Item = { q: string; opts: string[]; a?: number; exp?: string }

const { page } = useData()
const items = computed<Item[]>(() => {
  const p = (page.value.relativePath || '').replace(/\.md$/, '')
  return (QUIZ as Record<string, Item[]>)[p] || []
})

const picked = ref<Record<number, number>>({})
const locked = ref<Record<number, boolean>>({})

function pick(qi: number, oi: number) {
  if (locked.value[qi]) return
  picked.value = { ...picked.value, [qi]: oi }
  if (typeof items.value[qi]?.a === 'number') {
    locked.value = { ...locked.value, [qi]: true }
  }
}

function cls(qi: number, oi: number) {
  const sel = picked.value[qi]
  if (sel === undefined) return ''
  const ans = items.value[qi]?.a
  if (typeof ans !== 'number') return oi === sel ? 'is-sel' : ''
  if (oi === ans) return 'is-right'
  if (oi === sel) return 'is-wrong'
  return ''
}

function fbClass(qi: number) {
  const it = items.value[qi]
  const sel = picked.value[qi]
  if (!it || sel === undefined) return ''
  if (typeof it.a !== 'number') return 'is-pending'
  return sel === it.a ? 'is-ok' : 'is-no'
}

function feedback(qi: number, it: Item) {
  const sel = picked.value[qi]
  if (sel === undefined) return ''
  if (typeof it.a !== 'number') {
    return `你选了 ${it.opts[sel]}。正确答案与解析待补。`
  }
  if (sel === it.a) return `✅ 正确。${it.exp || ''}`
  return `❌ 不对。正确答案：${it.opts[it.a]}。${it.exp || ''}`
}
</script>
