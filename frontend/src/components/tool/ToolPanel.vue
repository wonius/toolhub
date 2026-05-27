<template>
  <div class="tool-panel">
    <div class="panel-empty" v-if="!toolStore.currentToolId">
      <el-icon :size="48"><Tools /></el-icon>
      <p>选择一个工具开始使用</p>
    </div>

    <!-- Diff 工具专用界面 -->
    <DiffPanel v-else-if="toolStore.currentToolId === 'diff'" />

    <!-- JSON 格式化专用界面 -->
    <JsonPanel v-else-if="toolStore.currentToolId === 'json'" />

    <template v-else>
      <!-- 动态表单渲染（包含操作按钮） -->
      <ToolRenderer />

      <div class="output-section" v-if="toolStore.outputValue">
        <div class="section-header">
          <span>输出</span>
          <div class="output-info">
            <el-button text size="small" @click="toolStore.swap" :disabled="!toolStore.outputValue">
              <Refresh /> 交换
            </el-button>
            <span class="exec-time" v-if="toolStore.executionTime">
              {{ toolStore.executionTime }}ms
            </span>
            <el-button text size="small" @click="copyOutput">
              <el-icon><CopyDocument /></el-icon> 复制
            </el-button>
          </div>
        </div>
        <el-input
          :model-value="typeof toolStore.outputValue === 'object' ? JSON.stringify(toolStore.outputValue, null, 2) : toolStore.outputValue"
          type="textarea"
          :rows="10"
          readonly
        />
      </div>

      <el-alert
        v-if="toolStore.error"
        type="error"
        :title="toolStore.error"
        :closable="false"
        class="error-alert"
      />
    </template>
  </div>
</template>

<script setup lang="ts">
import { Tools, CopyDocument, Refresh } from '@element-plus/icons-vue'
import { useToolStore } from '@/stores/toolStore'
import ToolRenderer from './ToolRenderer.vue'
import DiffPanel from './DiffPanel.vue'
import JsonPanel from './JsonPanel.vue'
import { ElMessage } from 'element-plus'

const toolStore = useToolStore()

function copyOutput() {
  if (toolStore.outputValue) {
    const text = typeof toolStore.outputValue === 'object'
      ? JSON.stringify(toolStore.outputValue)
      : toolStore.outputValue
    navigator.clipboard.writeText(text)
    ElMessage.success('已复制到剪贴板')
  }
}
</script>

<style scoped>
.tool-panel {
  padding: 24px;
  height: 100%;
  overflow: auto;
}

.panel-empty {
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: var(--text-muted);
  gap: 16px;
}

.input-section,
.output-section {
  margin-bottom: 16px;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
  font-size: 14px;
  color: var(--text-secondary);
}

.output-info {
  display: flex;
  align-items: center;
  gap: 12px;
}

.exec-time {
  font-size: 12px;
  color: var(--text-muted);
}

.error-alert {
  margin-top: 16px;
}
</style>
