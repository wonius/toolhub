<template>
  <div class="tool-layout">
    <AppHeader />
    <div class="layout-body">
      <ToolSidebar />
      <main class="main-content">
        <ToolPanel />
      </main>
    </div>
  </div>
</template>

<script setup lang="ts">
import AppHeader from './AppHeader.vue'
import ToolSidebar from './ToolSidebar.vue'
import ToolPanel from '@/components/tool/ToolPanel.vue'
import { onMounted } from 'vue'
import { useCategoryStore } from '@/stores/categoryStore'

const categoryStore = useCategoryStore()

onMounted(async () => {
  await categoryStore.fetchCategories()
  await categoryStore.fetchTools()
})
</script>

<style scoped>
.tool-layout {
  height: 100vh;
  display: flex;
  flex-direction: column;
}

.layout-body {
  flex: 1;
  display: flex;
  overflow: hidden;
}

.main-content {
  flex: 1;
  overflow: auto;
  background: var(--bg-primary);
}
</style>
