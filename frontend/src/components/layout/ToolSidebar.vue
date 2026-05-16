<template>
  <aside class="tool-sidebar">
    <div class="search-box">
      <el-input
        v-model="categoryStore.searchQuery"
        placeholder="搜索工具..."
        :prefix-icon="Search"
        clearable
      />
    </div>
    <div class="tool-list">
      <el-scrollbar>
        <div
          v-for="tool in categoryStore.filteredTools"
          :key="tool.id"
          class="tool-item"
          :class="{ active: tool.id === toolStore.currentToolId }"
          @click="toolStore.selectTool(tool.id)"
        >
          <div class="tool-icon" :style="{ background: getCategoryColor(tool.category) }">
            <ToolIcon :icon="getToolIcon(tool.id)" :size="18" />
          </div>
          <div class="tool-info">
            <div class="tool-name">{{ tool.name }}</div>
            <div class="tool-desc">{{ tool.description }}</div>
          </div>
        </div>
      </el-scrollbar>
    </div>
  </aside>
</template>

<script setup lang="ts">
import { Search } from '@element-plus/icons-vue'
import { useToolStore } from '@/stores/toolStore'
import { useCategoryStore } from '@/stores/categoryStore'
import ToolIcon from '@/components/common/ToolIcon.vue'

const toolStore = useToolStore()
const categoryStore = useCategoryStore()

// 分类颜色
const categoryColors: Record<string, string> = {
  encoder: '#6366f1',
  formatter: '#22c55e',
  text: '#f97316',
  developer: '#3b82f6',
  converter: '#ec4899',
  generator: '#eab308'
}

// 工具图标映射
const toolIconMap: Record<string, string> = {
  'base64': 'base64',
  'hash': 'hash',
  'url-encode': 'url-encode',
  'json': 'json',
  'xml': 'xml',
  'sql': 'sql',
  'html': 'html',
  'prompt-compress': 'prompt-compress',
  'diff': 'diff',
}

function getCategoryColor(category: string): string {
  return categoryColors[category] || '#6366f1'
}

function getToolIcon(toolId: string): string {
  return toolIconMap[toolId] || 'default'
}
</script>

<style scoped>
.tool-sidebar {
  width: 240px;
  background: var(--bg-secondary);
  border-right: 1px solid var(--border);
  display: flex;
  flex-direction: column;
}

.search-box {
  padding: 12px;
  border-bottom: 1px solid var(--border);
}

.tool-list {
  flex: 1;
  overflow: hidden;
}

.tool-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 16px;
  cursor: pointer;
  border-bottom: 1px solid var(--border);
  transition: background 0.2s;
}

.tool-item:hover {
  background: var(--bg-tertiary);
}

.tool-item.active {
  background: var(--accent);
}

.tool-icon {
  width: 34px;
  height: 34px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 8px;
  color: white;
  flex-shrink: 0;
}

.tool-info {
  flex: 1;
  min-width: 0;
}

.tool-name {
  font-size: 14px;
  color: var(--text-primary);
  margin-bottom: 2px;
}

.tool-desc {
  font-size: 11px;
  color: var(--text-muted);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.tool-item.active .tool-desc {
  color: rgba(255, 255, 255, 0.7);
}
</style>