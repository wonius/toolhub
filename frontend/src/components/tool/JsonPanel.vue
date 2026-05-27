<template>
  <div class="json-panel">
    <div class="action-row">
      <el-radio-group v-model="action" size="default">
        <el-radio-button value="format">格式化</el-radio-button>
        <el-radio-button value="minify">压缩</el-radio-button>
      </el-radio-group>
      <div class="action-buttons">
        <el-button size="small" @click="doSwap" :disabled="!outputText">
          <el-icon><Refresh /></el-icon> 交换
        </el-button>
        <el-button size="small" @click="clearAll">
          <el-icon><Delete /></el-icon> 清空
        </el-button>
        <el-button size="small" type="primary" @click="execute" :loading="loading">
          <el-icon v-if="!loading"><VideoPlay /></el-icon>
          {{ loading ? '处理中...' : '执行' }}
        </el-button>
      </div>
    </div>

    <div class="editor-area">
      <div class="editor-pane">
        <div class="pane-header">输入</div>
        <el-input
          v-model="inputText"
          type="textarea"
          :rows="15"
          placeholder="粘贴 JSON 内容..."
        />
      </div>

      <div class="editor-pane" v-if="action === 'format' && parsedData">
        <div class="pane-header">
          <span>结构树</span>
          <div class="tree-actions">
            <el-button size="small" text @click="expandAll">全部展开</el-button>
            <el-button size="small" text @click="collapseAll">全部收缩</el-button>
          </div>
        </div>
        <div class="tree-panel" ref="treePanelRef">
          <JsonTreeView
            :data="parsedData"
            :depth="0"
            :key-name="null"
          />
        </div>
      </div>

      <div class="editor-pane" v-else-if="outputText">
        <div class="pane-header">输出</div>
        <el-input
          :model-value="outputText"
          type="textarea"
          :rows="15"
          readonly
        />
      </div>
    </div>

    <el-alert
      v-if="error"
      type="error"
      :title="error"
      :closable="false"
    />
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { Refresh, Delete, VideoPlay } from '@element-plus/icons-vue'
import { apiClient } from '@/api'
import { useToolStore } from '@/stores/toolStore'
import JsonTreeView from './JsonTreeView.vue'

const toolStore = useToolStore()
const action = ref('format')
const inputText = ref('')
const outputText = ref('')
const parsedData = ref<any>(null)
const loading = ref(false)
const error = ref<string | null>(null)
const treePanelRef = ref<HTMLElement | null>(null)

async function execute() {
  if (!inputText.value.trim()) return
  loading.value = true
  error.value = null

  try {
    const response = await apiClient.execute('json', {
      action: action.value,
      content: inputText.value,
      indent: 2
    })
    if (response.success) {
      const output = response.data.output
      outputText.value = output.result || ''
      parsedData.value = output.parsed || null
    }
  } catch (e: any) {
    error.value = e.response?.data?.error?.message || '处理失败'
  } finally {
    loading.value = false
  }
}

function doSwap() {
  if (outputText.value) {
    inputText.value = outputText.value
    outputText.value = ''
    parsedData.value = null
  }
}

function clearAll() {
  inputText.value = ''
  outputText.value = ''
  parsedData.value = null
  error.value = null
}

function expandAll() {
  expandRecursive(true)
}

function collapseAll() {
  expandRecursive(false)
}

function expandRecursive(expand: boolean) {
  const treePanel = treePanelRef.value
  if (!treePanel) return
  const toggles = treePanel.querySelectorAll('.toggle')
  toggles.forEach((el) => {
    const span = el.querySelector('span')
    if (span) {
      if (expand && span.textContent === '▶') {
        (el as HTMLElement).click()
      } else if (!expand && span.textContent === '▼') {
        (el as HTMLElement).click()
      }
    }
  })
}
</script>

<style scoped>
.json-panel {
  padding: 16px;
  height: 100%;
}

.action-row {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 16px;
  background: var(--bg-tertiary);
  border-radius: 6px;
  margin-bottom: 16px;
  flex-wrap: wrap;
}

.action-buttons {
  display: flex;
  gap: 8px;
  margin-left: auto;
}

.action-buttons .el-button {
  min-width: 70px;
}

.editor-area {
  display: flex;
  gap: 16px;
  min-height: 400px;
}

.editor-pane {
  flex: 1;
  min-width: 0;
}

.pane-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
  font-size: 14px;
  color: var(--text-secondary);
}

.tree-actions {
  display: flex;
  gap: 8px;
}

.tree-panel {
  border: 1px solid var(--border);
  border-radius: 4px;
  padding: 12px;
  overflow: auto;
  max-height: 500px;
  background: var(--bg-primary);
}
</style>
