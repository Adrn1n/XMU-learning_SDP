<script setup lang="ts">
</script>

<template>
  <header class="sticky top-0 z-40 bg-white/85 backdrop-blur-md border-b border-slate-200">
    <div class="max-w-7xl mx-auto px-6 h-16 flex items-center justify-between gap-6">
      <a
        class="flex items-center gap-2.5 shrink-0"
        aria-label="首页"
      >
        <span
          class="w-9 h-9 rounded-xl bg-gradient-to-br from-indigo-500 to-sky-400 grid place-items-center text-white shadow-lg shadow-indigo-500/30"
        >
          <iconify-icon icon="lucide:box" width="20"></iconify-icon>
        </span>
        <span class="text-lg font-semibold tracking-tight">
          OneKey <span class="text-indigo-600">聚合云</span>
        </span>
      </a>
      <nav class="hidden lg:flex items-center gap-8 text-sm text-slate-600">
        <a class="nav-link" href="#flow">接入流程</a>
        <a class="nav-link" href="#pricing">定价</a>
        <a class="nav-link" href="#console">控制台</a>
        <a class="nav-link" href="#admin">管理后台</a>
        <a class="nav-link" href="#mobile">移动端</a>
      </nav>
      <div class="flex items-center gap-3">
        <a
          class="hidden sm:inline-flex items-center gap-1.5 px-4 h-9 rounded-lg text-sm font-medium text-slate-700 border border-slate-300 hover:border-indigo-400 hover:text-indigo-600 transition-colors"
          href="#console"
        >
          <iconify-icon icon="lucide:log-in" width="16"></iconify-icon>
          登录
        </a>
        <a class="btn-primary" href="#console">
          <iconify-icon icon="lucide:key-round" width="16"></iconify-icon>
          获取 Key
        </a>
      </div>
    </div>
  </header>
</template>
