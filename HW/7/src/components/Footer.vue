<script setup lang="ts">
</script>

<template>
  <footer class="bg-[#f6f8fc]">
    <div class="max-w-7xl mx-auto px-6 py-14">
      <div class="flex flex-col md:flex-row md:items-center md:justify-between gap-6">
        <div class="flex items-center gap-2.5">
          <span
            class="w-8 h-8 rounded-lg bg-gradient-to-br from-indigo-500 to-sky-400 grid place-items-center text-white"
          >
            <iconify-icon icon="lucide:box" width="17"></iconify-icon>
          </span>
          <span class="font-semibold tracking-tight">OneKey 聚合云</span>
        </div>
        <nav class="flex flex-wrap items-center gap-x-7 gap-y-3 text-sm text-slate-600">
          <a class="nav-link" href="#home">官网首页</a>
          <a class="nav-link" href="#console">用户控制台</a>
          <a class="nav-link" href="#admin">管理后台</a>
          <a class="nav-link" href="#mobile">移动端总览</a>
        </nav>
      </div>
      <p class="mt-8 text-xs text-slate-400">
        © 2026 OneKey 聚合云 · 模型价格以控制台实时计费页为准
      </p>
    </div>
  </footer>
</template>
