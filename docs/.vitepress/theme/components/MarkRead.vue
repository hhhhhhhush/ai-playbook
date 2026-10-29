<template>
  <div class="ap-mark">
    <button class="ap-mark-btn" :class="{ 'is-done': done }" @click="toggle">
      {{ done ? '✅ 已标记本章读完（点击取消）' : '☑️ 标记本章读完' }}
    </button>
    <span class="ap-mark-hint">记录存在你本机浏览器，不上传</span>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { useData, useRoute } from 'vitepress'

const KEY = 'aiph:read'
const { page } = useData()
const route = useRoute()

const id = computed(() => (page.value.relativePath || '').replace(/\.md$/, ''))
const done = ref(false)

function sync() {
  try {
    const raw = JSON.parse(localStorage.getItem(KEY) || '[]')
    done.value = Array.isArray(raw) && raw.includes(id.value)
  } catch {
    done.value = false
  }
}

function toggle() {
  let list: string[] = []
  try {
    const raw = JSON.parse(localStorage.getItem(KEY) || '[]')
    list = Array.isArray(raw) ? raw : []
  } catch {
    list = []
  }
  if (list.includes(id.value)) list = list.filter((x) => x !== id.value)
  else list.push(id.value)
  localStorage.setItem(KEY, JSON.stringify(list))
  done.value = list.includes(id.value)
  window.dispatchEvent(new Event('aiph:update'))
}

onMounted(sync)
</script>
