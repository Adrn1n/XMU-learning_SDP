<script setup lang="ts">
const steps = [
  {
    num: '01',
    title: '注册并获取 Key',
    desc:
      '手机号或邮箱注册，进入控制台创建项目，一键生成 API Key，支持为不同环境分配独立密钥与配额。',
    tip: '密钥加密存储，支持随时吊销',
    tipIcon: 'lucide:shield-check',
    tipColor: 'text-emerald-500',
  },
  {
    num: '02',
    title: '替换 base_url',
    desc:
      '把请求地址指向聚合网关，模型名沿用官方命名，同一套代码即可切换 Claude、GPT、Gemini。',
    tip: '首字节延迟 P95 &lt; 900ms',
    tipIcon: 'lucide:activity',
    tipColor: 'text-indigo-500',
    code: 'base_url = "https://api.onekey.ai/v1"\nmodel    = "claude-sonnet-4"',
  },
  {
    num: '03',
    title: '调用与监控',
    desc:
      '网关自动重试与故障转移，控制台实时查看用量、费用与延迟分布，支持设置额度告警阈值。',
    tip: '首字节延迟 P95 &lt; 900ms',
    tipIcon: 'lucide:activity',
    tipColor: 'text-indigo-500',
  },
]
</script>

<template>
  <section id="flow" class="max-w-7xl mx-auto px-6 py-20">
    <div class="section-header">
      <span class="section-kicker">三步接入</span>
      <h2 class="section-title">从注册到上线，只需三步</h2>
      <p class="mt-4 text-slate-600">
        兼容 OpenAI SDK 与 Anthropic SDK，不改业务代码，只改一行 base_url。
      </p>
    </div>

    <div class="mt-12 grid md:grid-cols-3 gap-6">
      <div
        v-for="(s, i) in steps"
        :key="s.num"
        class="card p-7 relative group fade-up"
        :style="{ animationDelay: `${i * 0.1}s` }"
      >
        <div class="flex items-center gap-3">
          <span
            class="w-10 h-10 rounded-xl bg-indigo-50 text-indigo-600 grid place-items-center font-bold"
          >
            {{ s.num }}
          </span>
          <h3 class="text-lg font-semibold">{{ s.title }}</h3>
        </div>
        <p class="mt-4 text-sm text-slate-600 leading-relaxed">{{ s.desc }}</p>
        <div class="mt-5 flex items-center gap-2 text-xs text-slate-500">
          <iconify-icon :icon="s.tipIcon" width="15" :class="s.tipColor"></iconify-icon>
          {{ s.tip }}
        </div>
        <pre
          v-if="s.code"
          class="mt-5 rounded-xl bg-slate-900 text-slate-100 text-[11.5px] leading-relaxed p-4 overflow-x-auto no-scrollbar group-hover:border-indigo-400 transition-colors"
        >
{{ s.code }}
</pre>
      </div>
    </div>
  </section>
</template>
