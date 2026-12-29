<script setup lang="ts">
const models = [
  { name: 'Claude', color: '#D97757', icon: 'simple-icons:anthropic' },
  { name: 'GPT', color: '#1A1A1A', icon: 'simple-icons:openai' },
  { name: 'Gemini', color: '#4285F4', icon: 'simple-icons:googlegemini' },
  { name: 'Llama', color: '#0866FF', icon: 'simple-icons:meta' },
  { name: 'Mistral', color: '#FA520F', icon: 'simple-icons:mistralai' },
  { name: 'DeepSeek', color: '#0866FF', icon: 'simple-icons:ollama' },
  { name: '通义千问', color: '#FF6A00', icon: 'simple-icons:alibabacloud' },
  { name: '开源模型', color: '#FFD21E', icon: 'simple-icons:huggingface' },
]
</script>

<template>
  <section class="relative overflow-hidden border-b border-slate-200">
    <div class="absolute inset-0 glow pointer-events-none" />

    <div class="relative max-w-7xl mx-auto px-6 pt-20 pb-24 text-center">
      <span
        class="inline-flex items-center gap-2 px-3.5 h-8 rounded-full bg-white border border-indigo-200 text-xs font-medium text-indigo-600 shadow-sm fade-up"
      >
        <iconify-icon icon="lucide:zap" width="14"></iconify-icon>
        已接入 12 家模型供应商 · 平均延迟 380ms · 可用性 99.95%
      </span>

      <h1 class="mt-7 text-5xl md:text-6xl font-bold tracking-tight leading-[1.12] text-slate-900 fade-up fade-up-delay-1">
        一个 Key 调用所有大模型
      </h1>

      <p class="mt-6 text-lg text-slate-600 max-w-2xl mx-auto fade-up fade-up-delay-2">
        聚合 Claude、GPT、Gemini，订阅价格按量计费
      </p>

      <div class="mt-9 flex flex-col sm:flex-row items-center justify-center gap-3 fade-up fade-up-delay-3">
        <a class="btn-primary" href="#console">
          <iconify-icon icon="lucide:key-round" width="18"></iconify-icon>
          获取 API Key
        </a>
        <a class="btn-ghost" href="#flow">
          <iconify-icon icon="lucide:book-open" width="18"></iconify-icon>
          查看接入文档
        </a>
      </div>

      <p class="mt-4 text-xs text-slate-500 fade-up fade-up-delay-4">
        免费注册即送 20 元体验额度，无需信用卡
      </p>

      <!-- 模型 Logo 一排 -->
      <div class="mt-14 fade-up fade-up-delay-5">
        <p class="text-xs font-semibold tracking-widest text-slate-400 uppercase mb-6">
          已支持的主流模型
        </p>
        <div class="flex flex-wrap justify-center gap-3">
          <span
            v-for="m in models"
            :key="m.name"
            class="icon-wrap"
            :style="{ borderColor: `rgba(0,0,0,0.12)` }"
          >
            <iconify-icon :icon="m.icon" :width="20" :style="{ color: m.color }"></iconify-icon>
            {{ m.name }}
          </span>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.glow {
  background: radial-gradient(
    circle at 50% 0%,
    rgba(99, 102, 241, 0.20),
    transparent 62%
  );
}
</style>
