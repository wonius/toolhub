<template>
  <div class="action-bar">
    <el-button @click="toolStore.swap" :disabled="!toolStore.outputValue">
      <el-icon><Refresh /></el-icon>
      交换
    </el-button>
    <el-button @click="toolStore.clear">
      <el-icon><Delete /></el-icon>
      清空
    </el-button>
    <el-button type="primary" @click="toolStore.process" :loading="toolStore.isProcessing">
      <el-icon v-if="!toolStore.isProcessing"><VideoPlay /></el-icon>
      执行
    </el-button>
  </div>
</template>

<script setup lang="ts">
import { Refresh, Delete, VideoPlay } from '@element-plus/icons-vue'
import { useToolStore } from '@/stores/toolStore'

const toolStore = useToolStore()
</script>

<style scoped>
.action-bar {
  display: flex;
  gap: 12px;
}
</style>
