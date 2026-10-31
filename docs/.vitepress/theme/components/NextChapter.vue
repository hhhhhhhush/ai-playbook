<template>
  <div v-if="next" class="ap-next">
    <div class="ap-next-label">{{ next.last ? '全书读完了' : '下一章' }}</div>
    <div class="ap-next-title" v-if="!next.last">{{ next.name }}</div>
    <p class="ap-next-hook">{{ next.hook }}</p>
    <a v-if="!next.last" class="ap-next-link" :href="`/${next.id}.html`">
      继续读第 {{ next.idx }} 章 →
    </a>
    <a v-else class="ap-next-link" href="/ch00.html">回到学习地图 →</a>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vitepress'

// 每章给下一章写一句"为什么值得继续"的钩子
const HOOKS: Record<string, { id: string; name: string; hook: string; idx: string; last?: boolean }> = {
  ch00: {
    id: 'ch01', name: 'AI 到底是什么', idx: '1',
    hook: 'AI 到底在干什么？下一章用一个"猜下一个字"的比喻，把大模型拆到你能讲给朋友听。'
  },
  ch01: {
    id: 'ch02', name: 'AI 发展史', idx: '2',
    hook: '为什么 2017 年那篇论文改天换地？下一章讲清这七十年里，哪几步才是真正的转折。'
  },
  ch02: {
    id: 'ch03', name: 'AI 产品全景图', idx: '3',
    hook: '工具太多，怎么选？下一章给你一张按任务分类的选型表，以及"什么时候压根别用 AI"。'
  },
  ch03: {
    id: 'ch04', name: '上手使用：从会问到会干', idx: '4',
    hook: '选完工具该动手了。下一章从"会问"讲到"会干"，带你搭出第一个能用的知识库。'
  },
  ch04: {
    id: 'ch05', name: 'API 与成本：钱花在哪', idx: '5',
    hook: '同样的活，有人一个月花 30 块，有人花 3,000。下一章把账单拆开给你看。'
  },
  ch05: {
    id: 'ch06', name: '本地部署', idx: '6',
    hook: '能不能不花钱、数据还不出门？下一章算清这笔账——包括它为什么可能反而更贵。'
  },
  ch06: {
    id: 'ch07', name: '智能体与自动化', idx: '7',
    hook: '会聊天的 AI 和会干活的 AI 差在哪？下一章让你亲手跑一遍 Agent 循环。'
  },
  ch07: {
    id: 'ch08', name: '逆向与安全', idx: '8',
    hook: '别人是怎么被打穿的？下一章从一行代码开始，看懂一个漏洞的完整链条。'
  },
  ch08: {
    id: 'ch09', name: '变现与商业', idx: '9',
    hook: '懂了技术，怎么把它变成钱？下一章讲清四种生意的真实门槛和天花板。'
  },
  ch09: {
    id: 'ch10', name: '工程进阶', idx: '10',
    hook: '接单靠运气，做产品靠工程。下一章教你写出带刹车、能维护的 Agent。'
  },
  ch10: {
    id: 'ch11', name: '硬核进阶', idx: '11',
    hook: '想再深一层？下一章讲逆向、渗透、免杀的原理与边界——以及为什么大多数"破解"根本不成立。'
  },
  ch11: {
    id: 'ch12', name: '附录', idx: '12',
    hook: '最后一章是工具书：术语、工具清单、避坑手册、题库。不用通读，需要时回来查。'
  },
  ch12: {
    id: 'ch00', name: '', idx: '', last: true,
    hook: '到这里全书走完了。如果只记得一句话，就记这句：先学会不亏，再谈赚；先搞清边界，再谈技术。'
  }
}

const route = useRoute()
const next = computed(() => {
  const m = route.path.match(/\/?(ch\d\d)/)
  return m ? HOOKS[m[1]] : null
})
</script>

<style scoped>
.ap-next {
  margin: 30px 0 10px;
  padding: 16px 18px;
  border: 1px solid var(--vp-c-divider);
  border-radius: 12px;
  background: linear-gradient(180deg, var(--vp-c-bg-soft, var(--vp-c-bg-alt)), var(--vp-c-bg));
}

.ap-next-label {
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.5px;
  color: var(--vp-c-brand-1, #3451b2);
  margin-bottom: 6px;
}

.ap-next-title {
  font-size: 17px;
  font-weight: 700;
  margin-bottom: 8px;
}

.ap-next-hook {
  margin: 0 0 12px;
  font-size: 14px;
  line-height: 1.75;
  color: var(--vp-c-text-2);
}

.ap-next-link {
  display: inline-block;
  font-size: 14px;
  font-weight: 600;
  color: var(--vp-c-brand-1, #3451b2);
  text-decoration: none;
  border-bottom: 1px solid transparent;
  transition: border-color 0.15s ease;
}

.ap-next-link:hover {
  border-color: var(--vp-c-brand-1, #3451b2);
}

@media (max-width: 640px) {
  .ap-next {
    padding: 13px 14px;
  }
  .ap-next-title {
    font-size: 16px;
  }
}
</style>
