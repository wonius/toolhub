<template>
  <div class="tool-renderer" v-if="toolStore.currentTool">
    <!-- 无操作类型的工具，操作按钮显示在顶部 -->
    <div v-if="!hasEnumField" class="action-bar-wrapper">
      <div class="action-bar">
        <el-button size="small" @click="toolStore.swap" :disabled="!toolStore.outputValue">
          <el-icon><Refresh /></el-icon> 交换
        </el-button>
        <el-button size="small" @click="toolStore.clear">
          <el-icon><Delete /></el-icon> 清空
        </el-button>
        <el-button size="small" type="primary" @click="toolStore.process" :loading="toolStore.isProcessing">
          <el-icon v-if="!toolStore.isProcessing"><VideoPlay /></el-icon>
          {{ toolStore.isProcessing ? '处理中...' : '执行' }}
        </el-button>
      </div>
    </div>

    <template v-for="(config, key) in inputSchema.properties" :key="key">
      <!-- 操作类型: 按钮组 -->
      <div v-if="config.enum" class="form-field action-row">
        <div class="action-label">{{ config.description || key }}</div>
        <div class="action-buttons">
          <el-radio-group
            v-model="toolStore.formData[key]"
            size="default"
          >
            <el-radio-button
              v-for="opt in config.enum"
              :key="opt"
              :value="opt"
            >
              {{ getActionLabel(opt) }}
            </el-radio-button>
          </el-radio-group>
        </div>
        <!-- 只在第一个枚举字段后显示操作按钮 -->
        <div v-if="key === firstEnumKey" class="action-buttons-inline">
          <el-button size="small" @click="toolStore.swap" :disabled="!toolStore.outputValue">
            <el-icon><Refresh /></el-icon> 交换
          </el-button>
          <el-button size="small" @click="toolStore.clear">
            <el-icon><Delete /></el-icon> 清空
          </el-button>
          <el-button size="small" type="primary" @click="toolStore.process" :loading="toolStore.isProcessing">
            <el-icon v-if="!toolStore.isProcessing"><VideoPlay /></el-icon>
            {{ toolStore.isProcessing ? '处理中...' : '执行' }}
          </el-button>
        </div>
      </div>

      <!-- 其他字段: 文本输入 -->
      <div v-else class="form-field">
        <label class="field-label">{{ config.description || key }}</label>
        <el-input
          v-model="toolStore.formData[key]"
          type="textarea"
          :rows="6"
          :placeholder="config.description || '请输入...'"
        />
      </div>
    </template>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { Refresh, Delete, VideoPlay } from '@element-plus/icons-vue'
import { useToolStore } from '@/stores/toolStore'

const toolStore = useToolStore()

const inputSchema = computed(() => {
  return toolStore.currentTool?.input_schema || { properties: {} }
})

const hasEnumField = computed(() => {
  return Object.values(inputSchema.value.properties || {}).some(
    (config: any) => config.enum
  )
})

const firstEnumKey = computed(() => {
  const props = inputSchema.value.properties || {}
  return Object.keys(props).find((k) => props[k].enum) || null
})

function getActionLabel(action: string): string {
  const labels: Record<string, string> = {
    encode: '编码',
    decode: '解码',
    compress: '压缩',
    decompress: '解压缩',
    format: '格式化',
    minify: '压缩',
    'side-by-side': '并排对比',
    unified: '统一对比'
  }
  return labels[action] || action
}
</script>

<style scoped>
.tool-renderer {
  padding: 16px;
}

.form-field {
  margin-bottom: 16px;
}

.action-row {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 16px;
  background: var(--bg-tertiary);
  border-radius: 6px;
  flex-wrap: wrap;
}

.action-label {
  font-size: 14px;
  color: var(--text-secondary);
  min-width: 80px;
}

.action-buttons {
  flex: 0 0 auto;
}

.action-buttons-inline {
  display: flex;
  gap: 8px;
  margin-left: auto;
}

.action-bar-wrapper {
  padding: 16px;
  background: var(--bg-tertiary);
  border-radius: 6px;
  margin-bottom: 16px;
}

.action-bar {
  display: flex;
  justify-content: center;
  gap: 16px;
}

.action-bar .el-button,
.action-buttons-inline .el-button {
  min-width: 70px;
}

.field-label {
  display: block;
  margin-bottom: 8px;
  font-size: 14px;
  color: var(--text-secondary);
}

.el-input {
  width: 100%;
}
</style>