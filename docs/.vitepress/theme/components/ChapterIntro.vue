<template>
  <div v-if="info" class="ap-intro">
    <div class="ap-intro-top">
      <span class="ap-intro-tag">本章产出</span>
      <span v-if="autoMin" class="ap-intro-min">⏱ 约 {{ autoMin }} 分钟</span>
    </div>

    <p class="ap-intro-goal">{{ info.can }}</p>

  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRoute } from 'vitepress'

// 每章"学完你能"一句话 + 预计分钟（来自各章开头由 update-meta.py 生成的值）
const INFO: Record<string, { can: string }> = {
  ch00: { can: '画出自己的学习路线：知道每个阶段该干什么、该跳什么' },
  ch01: { can: '用 token、上下文、幻觉这三个概念，解释你遇到的任何 AI 现象' },
  ch02: { can: '看到一个模型或概念，能判断它大概处在哪一波浪潮里' },
  ch03: { can: '面对一个具体任务，能选出"对的工具"，而不是"最贵/最有名的"' },
  ch04: { can: '搭出一个能用的知识库，以及一套自己的提示词模板库' },
  ch05: { can: '算清自己的账：钱花在哪、哪些是浪费、怎么砍掉一半' },
  ch06: { can: '判断自己该不该本地部署，并把模型跑起来、测出它的边界' },
  ch07: { can: '搭一个有边界、会转人工、不会自己烧钱的智能体' },
  ch08: { can: '看懂一个漏洞从代码到被利用的完整链条，也知道怎么修' },
  ch09: { can: '设计一个能卖的服务方案，并算出它到底值多少钱' },
  ch10: { can: '写出带刹车、能调试、能维护的 Agent 代码' },
  ch11: { can: '判断某项硬核技术该不该用、边界在哪、值不值得投入' },
  ch12: { can: '快速查到任何术语、工具、资源，不用翻整本书' }
}

const route = useRoute()

const slug = computed(() => {
  const m = route.path.match(/\/?(ch\d\d)/)
  return m ? m[1] : ''
})
const info = computed(() => INFO[slug.value] || null)

// 时间从页面上的「预计阅读 X 分钟」自动读取，避免和正文不一致
const autoMin = ref<number | null>(null)
onMounted(() => {
  const text = document.body.innerText || ''
  const m = text.match(/预计阅读\s*(\d+)\s*分钟/)
  if (m) autoMin.value = Number(m[1])
})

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
  margin: 0;
  font-size: 14.5px;
  line-height: 1.65;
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
