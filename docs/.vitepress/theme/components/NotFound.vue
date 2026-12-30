<template>
  <div class="ap404">
    <div class="ap404-code">404</div>
    <h1 class="ap404-title">这一页不见了</h1>
    <p class="ap404-desc">大概率是地址打错了一个字符，或者这个页面还没写出来。</p>

    <div class="ap404-actions">
      <a class="ap404-btn is-primary" href="/">回到首页</a>
      <a class="ap404-btn" href="/ch00.html">从第 0 章开始</a>
    </div>

    <p class="ap404-tip">
      想找具体内容？点右上角的搜索（或按 <kbd>Ctrl</kbd>/<kbd>Cmd</kbd> + <kbd>K</kbd>），直接搜关键词——比如「沙箱」「中转站」「量化」「卡密」。
    </p>

    <div class="ap404-links">
      <span>常去的地方：</span>
      <a href="/ch00.html">学习地图</a>
      <a href="/ch04.html">上手使用</a>
      <a href="/about.html">关于与反馈</a>
      <a href="/ch07.html">智能体</a>
      <a href="/ch12.html">附录</a>
      <a href="/changelog.html">更新日志</a>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useData } from 'vitepress'

const { site } = useData()
</script>
