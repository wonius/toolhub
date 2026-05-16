<template>
  <header class="app-header">
    <div class="header-left">
      <span class="logo">⚡ ToolHub</span>
    </div>
    <div class="header-center">
      <div class="category-tabs">
        <button
          class="category-tab"
          :class="{ active: !categoryStore.currentCategoryId }"
          @click="categoryStore.selectCategory(null)"
        >
          <span class="tab-icon">◉</span>
          全部
        </button>
        <button
          v-for="cat in categoryStore.categories"
          :key="cat.id"
          class="category-tab"
          :class="{ active: categoryStore.currentCategoryId === cat.id }"
          @click="categoryStore.selectCategory(cat.id)"
        >
          <span class="tab-dot" :style="{ background: getCategoryColor(cat.id) }"></span>
          {{ cat.name }}
        </button>
      </div>
    </div>
    <div class="header-right">
      <el-dropdown trigger="click" @command="handleThemeChange">
        <button class="theme-trigger">
          <span>{{ currentThemeName }}</span>
          <el-icon><ArrowDown /></el-icon>
        </button>
        <template #dropdown>
          <el-dropdown-menu>
            <el-dropdown-item command="dark">深色 (VSCode)</el-dropdown-item>
            <el-dropdown-item command="light">浅色</el-dropdown-item>
            <el-dropdown-item command="ocean">海洋蓝</el-dropdown-item>
            <el-dropdown-item command="forest">森林绿</el-dropdown-item>
          </el-dropdown-menu>
        </template>
      </el-dropdown>
    </div>
  </header>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { ArrowDown } from '@element-plus/icons-vue'
import { useCategoryStore } from '@/stores/categoryStore'
import { useThemeStore } from '@/stores/themeStore'

const categoryStore = useCategoryStore()
const themeStore = useThemeStore()

const currentThemeName = computed(() => {
  const names: Record<string, string> = {
    dark: '深色',
    light: '浅色',
    ocean: '海洋蓝',
    forest: '森林绿'
  }
  return names[themeStore.currentTheme] || '深色'
})

const categoryColors: Record<string, string> = {
  encoder: '#6366f1',
  formatter: '#22c55e',
  text: '#f97316',
  developer: '#3b82f6',
  converter: '#ec4899',
  generator: '#eab308'
}

function getCategoryColor(category: string): string {
  return categoryColors[category] || '#6366f1'
}

function handleThemeChange(theme: string) {
  themeStore.setTheme(theme as any)
}
</script>

<style scoped>
.app-header {
  height: 48px;
  background: var(--bg-secondary);
  border-bottom: 1px solid var(--border);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 16px;
}

.header-left .logo {
  font-size: 16px;
  font-weight: 600;
  color: var(--accent);
}

.header-center {
  flex: 1;
  display: flex;
  justify-content: center;
}

.category-tabs {
  display: flex;
  gap: 4px;
}

.category-tab {
  background: transparent;
  border: none;
  color: var(--text-secondary);
  padding: 8px 16px;
  cursor: pointer;
  border-radius: 4px;
  font-size: 14px;
  transition: all 0.2s;
  display: flex;
  align-items: center;
  gap: 6px;
}

.tab-icon {
  font-size: 12px;
}

.tab-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
}

.category-tab:hover {
  background: var(--bg-tertiary);
  color: var(--text-primary);
}

.category-tab.active {
  background: var(--accent);
  color: white;
}

.category-tab.active .tab-dot {
  background: white !important;
}

.theme-trigger {
  background: transparent;
  border: 1px solid var(--border);
  color: var(--text-primary);
  padding: 6px 12px;
  border-radius: 4px;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 13px;
}

.theme-trigger:hover {
  border-color: var(--accent);
}
</style>