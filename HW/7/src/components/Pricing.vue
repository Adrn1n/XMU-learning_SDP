<script setup lang="ts">
const plans = [
  {
    name: '开发者版',
    subtitle: '适合个人项目与原型验证',
    price: '¥0',
    period: '/月 + 按量计费',
    featured: false,
    color: 'text-indigo-600',
    listColor: 'text-slate-600',
    checkColor: 'text-indigo-600',
    items: [
      '全部 12 家供应商模型',
      '20 元体验额度',
      '60 RPM 速率上限',
      '7 天用量日志',
    ],
    cta: '免费开始',
    ctaVariant: 'ghost',
    href: '#console',
  },
  {
    name: '专业版',
    subtitle: '适合稳定运行的生产业务',
    price: '¥199',
    period: '/月 + 按量计费',
    featured: true,
    color: 'text-indigo-400',
    listColor: 'text-slate-200',
    checkColor: 'text-indigo-400',
    items: [
      '调用价 9 折，缓存命中再降 50%',
      '600 RPM 速率上限 + 突发扩容',
      '自动故障转移与多账号调度',
      '90 天用量日志与对账导出',
      '工单 4 小时响应',
    ],
    cta: '开通专业版',
    ctaVariant: 'primary',
    href: '#console',
  },
  {
    name: '企业版',
    subtitle: '适合多团队协作与合规要求',
    price: '按需报价',
    period: '',
    featured: false,
    color: 'text-indigo-600',
    listColor: 'text-slate-600',
    checkColor: 'text-indigo-600',
    items: [
      '专属带宽与私有路由',
      '子账号、预算与审批流',
      '合同、专票与阶梯折扣',
      '专属技术经理 1v1 支持',
    ],
    cta: '联系商务',
    ctaVariant: 'ghost',
    href: '#admin',
  },
]
</script>

<template>
  <section id="pricing" class="bg-white border-y border-slate-200">
    <div class="max-w-7xl mx-auto px-6 py-20">
      <div class="section-header">
        <span class="section-kicker">定价</span>
        <h2 class="section-title">订阅价格，按量计费</h2>
        <p class="mt-4 text-slate-600">
          按月订阅获得折扣与更高速率上限，实际费用按 Token 用量结算，用多少付多少。
        </p>
      </div>

      <div class="mt-12 grid lg:grid-cols-3 gap-6 items-stretch">
        <div
          v-for="p in plans"
          :key="p.name"
          class="rounded-2xl border border-slate-200 bg-white p-8 flex flex-col"
          :class="{
            'border-2 border-indigo-500 bg-slate-900 text-white shadow-2xl shadow-indigo-600/20':
              p.featured,
            'border-slate-200 bg-white text-slate-900': !p.featured,
          }"
        >
          <span
            v-if="p.featured"
            class="absolute -top-3 left-1/2 -translate-x-1/2 px-3 h-7 inline-flex items-center rounded-full bg-indigo-500 text-xs font-semibold tracking-wide"
          >
            最受欢迎
          </span>
          <h3 class="text-lg font-semibold">{{ p.name }}</h3>
          <p :class="p.featured ? 'mt-2 text-sm text-slate-400' : 'mt-2 text-sm text-slate-500'">
            {{ p.subtitle }}
          </p>
          <div class="mt-6 flex items-end gap-1.5">
            <span class="text-4xl font-bold tracking-tight">{{ p.price }}</span>
            <span
              :class="
                p.featured ? 'text-sm text-slate-400 pb-1' : 'text-sm text-slate-500 pb-1'
              "
            >
              {{ p.period }}
            </span>
          </div>
          <ul class="mt-7 space-y-3 text-sm flex-1">
            <li
              v-for="(item, i) in p.items"
              :key="i"
              class="flex gap-2.5"
            >
              <iconify-icon
                class="shrink-0 mt-0.5"
                :width="17"
                icon="lucide:check"
                :class="p.checkColor"
              ></iconify-icon>
              {{ item }}
            </li>
          </ul>
          <a
            :href="p.href"
            class="mt-8 h-11 rounded-xl grid place-items-center text-sm font-medium transition-all active:scale-95"
            :class="
              p.ctaVariant === 'primary'
                ? 'bg-indigo-500 text-white font-semibold hover:bg-indigo-400'
                : 'border border-slate-300 text-slate-800 hover:border-indigo-400 hover:text-indigo-600'
            "
          >
            {{ p.cta }}
          </a>
        </div>
      </div>
    </div>
  </section>
</template>
