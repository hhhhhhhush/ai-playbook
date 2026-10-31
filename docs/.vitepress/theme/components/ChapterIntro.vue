<template>
  <div v-if="info" class="ap-intro">
    <div class="ap-intro-top">
      <span class="ap-intro-tag">本章产出</span>
      <span class="ap-intro-min">⏱ 约 {{ info.min }} 分钟</span>
    </div>

    <p class="ap-intro-goal">{{ info.can }}</p>

    <div v-if="sections.length" class="ap-intro-toc">
      <button
        v-for="s in sections"
        :key="s.id"
        class="ap-intro-chip"
        :title="s.text"
        @click="jump(s.id)"
      >
        {{ s.short }}
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, watch } from 'vue'
import { useRoute } from 'vitepress'

// 每章"学完你能"一句话 + 预计分钟（来自各章开头由 update-meta.py 生成的值）
const INFO: Record<string, { min: number; can: string }> = {
  ch00: { min: 18, can: '画出自己的学习路线：知道每个阶段该干什么、该跳什么' },
  ch01: { min: 65, can: '用 token、上下文、幻觉这三个概念，解释你遇到的任何 AI 现象' },
  ch02: { min: 27, can: '看到一个模型或概念，能判断它大概处在哪一波浪潮里' },
  ch03: { min: 38, can: '面对一个具体任务，能选出"对的工具"，而不是"最贵/最有名的"' },
  ch04: { min: 52, can: '搭出一个能用的知识库，以及一套自己的提示词模板库' },
  ch05: { min: 56, can: '算清自己的账：钱花在哪、哪些是浪费、怎么砍掉一半' },
  ch06: { min: 62, can: '判断自己该不该本地部署，并把模型跑起来、测出它的边界' },
  ch07: { min: 44, can: '搭一个有边界、会转人工、不会自己烧钱的智能体' },
  ch08: { min: 45, can: '看懂一个漏洞从代码到被利用的完整链条，也知道怎么修' },
  ch09: { min: 36, can: '设计一个能卖的服务方案，并算出它到底值多少钱' },
  ch10: { min: 47, can: '写出带刹车、能调试、能维护的 Agent 代码' },
  ch11: { min: 47, can: '判断某项硬核技术该不该用、边界在哪、值不值得投入' },
  ch12: { min: 15, can: '快速查到任何术语、工具、资源，不用翻整本书' }
}

const route = useRoute()
const sections = ref<{ id: string; text: string; short: string }[]>([])

const slug = computed(() => {
  const m = route.path.match(/\/?(ch\d\d)/)
  return m ? m[1] : ''
})
const info = computed(() => INFO[slug.value] || null)

function collect() {
  // 只取正文里的 h2，跳过组件标题
  const nodes = Array.from(document.querySelectorAll('.vp-doc h2')) as HTMLElement[]
  sections.value = nodes
    .filter((el) => el.id && el.textContent)
    .map((el) => {
      const text = (el.textContent || '').trim()
      // 去掉"1.2 "这类编号前缀，只留名字；过长则截断
      const short = text.replace(/^[0-9]+(\.[0-9]+)?\s*/, '')
      return { id: el.id, text, short }
    })
}

function jump(id: string) {
  const el = document.getElementById(id)
  if (!el) return
  el.scrollIntoView({ behavior: 'smooth', block: 'start' })
  history.replaceState(null, '', '#' + id)
}

onMounted(() => setTimeout(collect, 120))
watch(() => route.path, () => setTimeout(collect, 260))
</script>

<style scoped>
.ap-intro {
  margin: 18px 0 26px;
  padding: 14px 16px;
  border: 1px solid var(--vp-c-divider);
  border-left: 3px solid var(--vp-c-brand-1, #3451b2);
  border-radius: 10px;
  background: var(--vp-c-bg-soft, var(--vp-c-bg-alt));
}

.ap-intro-top {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 8px;
}

.ap-intro-tag {
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.5px;
  color: var(--vp-c-brand-1, #3451b2);
}

.ap-intro-min {
  font-size: 12px;
  opacity: 0.65;
}

.ap-intro-goal {
  margin: 0 0 10px;
  font-size: 14.5px;
  line-height: 1.65;
}

.ap-intro-toc {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.ap-intro-chip {
  max-width: 210px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  padding: 3px 9px;
  border: 1px solid var(--vp-c-divider);
  border-radius: 999px;
  font-size: 12px;
  line-height: 1.5;
  color: var(--vp-c-text-2);
  background: var(--vp-c-bg);
  cursor: pointer;
  transition: all 0.15s ease;
}

.ap-intro-chip:hover {
  color: var(--vp-c-brand-1, #3451b2);
  border-color: var(--vp-c-brand-1, #3451b2);
}

@media (max-width: 640px) {
  .ap-intro {
    padding: 12px;
  }
  .ap-intro-goal {
    font-size: 14px;
  }
}
</style>
