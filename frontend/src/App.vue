<template>
  <div class="app">
    <ToolLayout />
  </div>
</template>

<script setup lang="ts">
import ToolLayout from '@/components/layout/ToolLayout.vue'
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

/* 默认深色主题（会在 main.ts 中被 themeStore 覆盖） */
:root {
  --bg-primary: #1e1e1e;
  --bg-secondary: #252526;
  --bg-tertiary: #2d2d2d;
  --bg-elevated: #333333;
  --text-primary: #ffffff;
  --text-secondary: #cccccc;
  --text-muted: #808080;
  --accent: #007acc;
  --accent-hover: #1e8ad2;
  --border: #3c3c3c;
  --success: #4ec9b0;
  --warning: #dcdcaa;
  --error: #f14c4c;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  background-color: var(--bg-primary);
  color: var(--text-primary);
}

.app {
  min-height: 100vh;
}
</style>