<template>
  <div v-if="info" class="ap-intro">
    <div class="ap-intro-top">
      <span class="ap-intro-tag">本章产出</span>
      <span v-if="autoMin" class="ap-intro-min">⏱ 约 {{ autoMin }} 分钟</span>
      <span v-if="dev" class="ap-intro-dev">{{ dev === '💻' ? '💻 需电脑' : '📱/💻 都行' }}</span>
    </div>

    <p class="ap-intro-goal"><b>学完能得到：</b>{{ info.can }}</p>
    <p v-if="info.pre" class="ap-intro-meta"><b>前置：</b>{{ info.pre }}</p>
    <p v-if="info.stuck" class="ap-intro-meta"><b>卡住先看：</b>{{ info.stuck }}</p>

  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRoute } from 'vitepress'

// 每章"学完你能"一句话 + 预计分钟（来自各章开头由 update-meta.py 生成的值）
const INFO: Record<string, { can: string; pre?: string; stuck?: string; dev?: string }> = {
  ch00: { can: '画出自己的学习路线：知道每个阶段该干什么、该跳什么', pre: '只要一个浏览器', stuck: '先看本章「怎么用这门教程」' },
  ch01: { can: '用 token、上下文、幻觉这三个概念，解释你遇到的任何 AI 现象', pre: '前四章零代码要求', stuck: '卡住时先看「一句话版本」再回到例子' },
  ch02: { can: '看到一个模型或概念，能判断它大概处在哪一波浪潮里', pre: '选读，可跳过，不影响主线', stuck: '只想用工具可以直接跳到第 3 章' },
  ch03: { can: '面对一个具体任务，能选出"对的工具"，而不是"最贵/最有名的"', pre: '读完第 1 章即可', stuck: '先看章首的选型三行决策' },
  ch04: { can: '搭出一个能回答你自己资料的原型，以及一套提示词模板库', pre: '一个浏览器；做真代码 Lab 时再装 Python', stuck: '先做 Lab 4-1 的门①' },
  ch05: { can: '算清自己的账：钱花在哪、哪些是浪费、怎么砍掉一半', pre: '不需要写代码；会加减乘除即可', stuck: '先看 5.2 那张账，再看公式' },
  ch06: { can: '判断自己该不该本地部署，并把模型跑起来、测出它的边界', pre: '需要一台有显卡的电脑与命令行基础', stuck: '先做 6.1 的选择题，再决定装不装' },
  ch07: { can: '搭一个有边界、会转人工、不会自己烧钱的智能体', pre: '需要会调用 API；不用先学写 Agent', stuck: '先用现成平台跑通 7 章主线' },
  ch08: { can: '看懂一个漏洞从代码到被利用的完整链条，也知道怎么修', pre: '选修支线；可只读防御结论', stuck: '只想用工作台时跳过本章不影响主线' },
  ch09: { can: '设计一个能卖的服务方案，并算出它到底值多少钱', pre: '读完第 4–5 章更顺', stuck: '先看「先讲怎么卖」再回第 10 章' },
  ch10: { can: '写出带刹车、能调试、能维护的 Agent 代码', pre: '需要基础 Python 和命令行；先读「最小 Python 桥接」', stuck: '函数看不懂时先补语法，不影响前面章节' },
  ch11: { can: '判断某项硬核技术该不该用、边界在哪、值不值得投入', pre: '选修附录；只读防御与授权结论也可', stuck: '跳过不影响主线通关' },
  ch12: { can: '快速查到任何术语、工具、资源，不用翻整本书', pre: '随时可查', stuck: '用顶部搜索找关键词' }
}

const route = useRoute()

const slug = computed(() => {
  const m = route.path.match(/\/?(ch\d\d)/)
  return m ? m[1] : ''
})
const info = computed(() => INFO[slug.value] || null)

// 设备标识：哪些章纯手机也能学（📱💻），哪些章需要电脑（💻）
const DESKTOP_ONLY = new Set(['ch06', 'ch08', 'ch10', 'ch11'])
const dev = computed(() => (slug.value ? (DESKTOP_ONLY.has(slug.value) ? '💻' : '📱💻') : ''))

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

.ap-intro-dev {
  margin-left: auto;
  font-size: 12px;
  color: var(--vp-c-text-2);
}

.ap-intro-goal {
  margin: 0 0 4px;
  font-size: 14.5px;
  line-height: 1.65;
}

.ap-intro-meta {
  margin: 0;
  font-size: 12.5px;
  line-height: 1.6;
  color: var(--vp-c-text-2);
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
