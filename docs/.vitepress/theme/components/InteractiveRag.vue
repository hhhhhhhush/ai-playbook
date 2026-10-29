<script setup>
import { ref, computed } from 'vue'

const docs = ref([
  '退货政策：收到货 7 天内可无理由退货，需保持包装完整，退货运费由买家承担。',
  '发货时间：下单后 48 小时内发货，偏远地区延迟到 72 小时。',
  '发票问题：支持开具电子发票，下单时在备注填税号和邮箱。'
])
const query = ref('退货要自己出运费吗')
const ran = ref(false)

const PRESETS = [
  '退货要自己出运费吗',
  '多久能发货',
  '能开发票吗',
  '能便宜点吗'
]

function tokenize(t) {
  return t.match(/[\u4e00-\u9fa5]|[a-zA-Z]+|\d+/g) || []
}

function cosine(a, b) {
  let dot = 0, na = 0, nb = 0
  for (let i = 0; i < a.length; i++) {
    dot += a[i] * b[i]
    na += a[i] * a[i]
    nb += b[i] * b[i]
  }
  return na && nb ? dot / (Math.sqrt(na) * Math.sqrt(nb)) : 0
}

const result = ref([])

function run() {
  const list = docs.value.filter((d) => d.trim())
  if (!list.length) return
  const vocab = [...new Set(list.flatMap((d) => tokenize(d)))]
  const vec = (t) => {
    const tf = {}
    for (const w of tokenize(t)) tf[w] = (tf[w] || 0) + 1
    const total = Object.values(tf).reduce((s, v) => s + v, 0) || 1
    return vocab.map((w) => (tf[w] || 0) / total)
  }
  const docsVec = list.map(vec)
  const qv = vec(query.value)
  result.value = list
    .map((d, i) => ({ doc: d, score: cosine(qv, docsVec[i]) }))
    .sort((a, b) => b.score - a.score)
  ran.value = true
}

const topHits = computed(() => result.value.slice(0, 2))

const prompt = computed(() => {
  if (!ran.value) return ''
  const ctx = topHits.value.map((h, i) => `[资料${i + 1}] ${h.doc}`).join('\n\n')
  return `你是一个客服助手。只根据下面的资料回答。
资料里没有的信息，直接说「资料里没写」，不要自己编。

${ctx}

用户问：${query.value}
答：`
})

function pct(s) {
  return Math.round(s * 100)
}
</script>

<template>

<div class="ir">
  <p class="ir-hint">
    下面三份「资料」你可以随便改。改完敲一个问题，点按钮——<strong>整个过程在你自己浏览器里算完，没有联网、没有服务器、没装任何东西。</strong>
  </p>

  <div class="ir-docs">
    <label v-for="(d, i) in docs" :key="i" class="ir-doc">
      <span class="ir-tag">资料 {{ i + 1 }}</span>
      <textarea v-model="docs[i]" rows="2" spellcheck="false"></textarea>
    </label>
  </div>

  <div class="ir-q">
    <input v-model="query" placeholder="敲一个你的问题" @keyup.enter="run" />
    <button @click="run">检索</button>
  </div>

  <div class="ir-presets">
    <span>试试：</span>
    <button v-for="p in PRESETS" :key="p" class="ir-chip" @click="(query = p), run()">{{ p }}</button>
  </div>

  <div v-if="ran" class="ir-out">
    <div class="ir-title">检索结果（按相似度排序）</div>
    <div v-for="(r, i) in result" :key="i" class="ir-row">
      <div class="ir-score" :class="{ hit: i === 0 }">{{ pct(r.score) }}<small>分</small></div>
      <div class="ir-bar"><i :style="{ width: pct(r.score) + '%' }"></i></div>
      <div class="ir-txt">{{ r.doc }}</div>
    </div>

    <div class="ir-title">最终发给模型的提示词（模型只看得到这个）</div>
    <pre class="ir-prompt">{{ prompt }}</pre>
    <p class="ir-note">
      看到分数了吗？第一名只有 {{ pct(result[0]?.score || 0) }} 分，第二名 {{ pct(result[1]?.score || 0) }} 分。
      把问题换成资料里完全没有的东西（比如「能便宜点吗」），你会发现分数全线跌到接近 0——
      <strong>这时候模型手里是一堆不相关的资料，它只能编。</strong>
    </p>
  </div>
</div>

</template>

<style scoped>
.ir {
  border: 1px solid var(--vp-c-divider);
  border-radius: 10px;
  padding: 16px 18px;
  margin: 20px 0;
  background: var(--vp-c-bg-soft);
}
.ir-hint {
  font-size: 14px;
  color: var(--vp-c-text-2);
  margin: 0 0 14px;
  line-height: 1.7;
}
.ir-docs {
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.ir-doc {
  display: flex;
  gap: 8px;
  align-items: flex-start;
}
.ir-tag {
  flex: 0 0 56px;
  font-size: 12px;
  color: var(--vp-c-text-2);
  padding-top: 6px;
}
.ir-doc textarea {
  flex: 1;
  font-size: 13px;
  line-height: 1.6;
  padding: 6px 8px;
  border: 1px solid var(--vp-c-divider);
  border-radius: 6px;
  background: var(--vp-c-bg);
  color: var(--vp-c-text-1);
  resize: vertical;
  font-family: inherit;
}
.ir-q {
  display: flex;
  gap: 8px;
  margin: 14px 0 10px;
}
.ir-q input {
  flex: 1;
  padding: 8px 10px;
  border: 1px solid var(--vp-c-divider);
  border-radius: 6px;
  background: var(--vp-c-bg);
  color: var(--vp-c-text-1);
  font-size: 14px;
}
.ir-q button {
  flex: 0 0 auto;
  padding: 8px 20px;
  border: none;
  border-radius: 6px;
  background: var(--vp-c-brand-1);
  color: #fff;
  font-size: 14px;
  cursor: pointer;
  font-weight: 600;
}
.ir-q button:hover {
  background: var(--vp-c-brand-2);
}
.ir-presets {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  align-items: center;
  font-size: 12px;
  color: var(--vp-c-text-2);
}
.ir-chip {
  padding: 3px 10px;
  border: 1px solid var(--vp-c-divider);
  border-radius: 999px;
  background: transparent;
  color: var(--vp-c-text-2);
  font-size: 12px;
  cursor: pointer;
}
.ir-chip:hover {
  border-color: var(--vp-c-brand-1);
  color: var(--vp-c-brand-1);
}
.ir-out {
  margin-top: 18px;
  border-top: 1px dashed var(--vp-c-divider);
  padding-top: 14px;
}
.ir-title {
  font-size: 13px;
  font-weight: 600;
  color: var(--vp-c-text-2);
  margin: 12px 0 8px;
}
.ir-row {
  display: grid;
  grid-template-columns: 56px 1fr;
  gap: 8px;
  align-items: center;
  margin-bottom: 8px;
}
.ir-score {
  font-size: 16px;
  font-weight: 700;
  color: var(--vp-c-text-3);
  text-align: right;
  font-variant-numeric: tabular-nums;
}
.ir-score.hit {
  color: var(--vp-c-brand-1);
}
.ir-score small {
  font-size: 10px;
  font-weight: 400;
  margin-left: 1px;
}
.ir-bar {
  height: 6px;
  border-radius: 3px;
  background: var(--vp-c-default-soft);
  overflow: hidden;
}
.ir-bar i {
  display: block;
  height: 100%;
  background: var(--vp-c-brand-1);
  border-radius: 3px;
  transition: width 0.35s ease;
}
.ir-txt {
  grid-column: 1 / -1;
  font-size: 12px;
  color: var(--vp-c-text-2);
  line-height: 1.6;
  padding-left: 64px;
}
.ir-prompt {
  font-size: 12.5px;
  line-height: 1.75;
  padding: 12px 14px;
  border-radius: 8px;
  background: var(--vp-code-block-bg);
  color: var(--vp-c-text-1);
  overflow-x: auto;
  white-space: pre-wrap;
  word-break: break-word;
}
.ir-note {
  font-size: 13px;
  color: var(--vp-c-text-2);
  line-height: 1.75;
  margin: 12px 0 0;
}
</style>
