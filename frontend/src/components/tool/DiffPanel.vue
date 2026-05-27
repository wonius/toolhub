<template>
  <div class="diff-panel">
    <!-- 输入区域 -->
    <div class="diff-inputs">
      <div class="diff-input left">
        <div class="input-header">
          <span>原始文本</span>
          <el-button text size="small" @click="leftText = ''">清空</el-button>
        </div>
        <el-input
          v-model="leftText"
          type="textarea"
          :rows="6"
          placeholder="粘贴原始文本..."
        />
      </div>

      <div class="diff-actions">
        <el-button type="primary" @click="compare" :loading="isComparing">
          对比
        </el-button>
      </div>

      <div class="diff-input right">
        <div class="input-header">
          <span>修改后文本</span>
          <el-button text size="small" @click="rightText = ''">清空</el-button>
        </div>
        <el-input
          v-model="rightText"
          type="textarea"
          :rows="6"
          placeholder="粘贴修改后的文本..."
        />
      </div>
    </div>

    <!-- 统计信息 -->
    <div v-if="diffResult" class="diff-stats">
      <span class="stat added">+{{ diffResult.stats.added }} 字符新增</span>
      <span class="stat removed">-{{ diffResult.stats.removed }} 字符删除</span>
      <span class="stat unchanged">{{ diffResult.stats.unchanged }} 行未变</span>
    </div>

    <!-- 输出区域 -->
    <div v-if="diffResult" class="diff-outputs">
      <div class="diff-output left">
        <div class="output-header">
          <span>原始版本</span>
        </div>
        <div class="output-content" ref="leftScrollRef" @scroll="syncScroll('left')">
          <div
            v-for="(line, idx) in diffResult.left_lines"
            :key="idx"
            class="diff-line"
            :class="'line-' + line.type"
          >
            <span class="line-indicator">{{ getIndicator(line.type, 'left') }}</span>
            <span class="line-content">
              <template v-if="Array.isArray(line.content)">
                <span
                  v-for="(ch, ci) in line.content"
                  :key="ci"
                  class="char"
                  :class="'char-' + ch.type"
                >{{ ch.char }}</span>
              </template>
              <template v-else>{{ line.content || ' ' }}</template>
            </span>
          </div>
        </div>
      </div>

      <div class="diff-output right">
        <div class="output-header">
          <span>修改后版本</span>
        </div>
        <div class="output-content" ref="rightScrollRef" @scroll="syncScroll('right')">
          <div
            v-for="(line, idx) in diffResult.right_lines"
            :key="idx"
            class="diff-line"
            :class="'line-' + line.type"
          >
            <span class="line-indicator">{{ getIndicator(line.type, 'right') }}</span>
            <span class="line-content">
              <template v-if="Array.isArray(line.content)">
                <span
                  v-for="(ch, ci) in line.content"
                  :key="ci"
                  class="char"
                  :class="'char-' + ch.type"
                >{{ ch.char }}</span>
              </template>
              <template v-else>{{ line.content || ' ' }}</template>
            </span>
          </div>
        </div>
      </div>
    </div>

    <!-- 空状态 -->
    <div v-if="!diffResult" class="diff-empty">
      <p>点击"对比"按钮查看差异</p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { apiClient } from '@/api'
import { ElMessage } from 'element-plus'

const leftText = ref('')
const rightText = ref('')
const isComparing = ref(false)
const diffResult = ref<any>(null)
const leftScrollRef = ref<HTMLElement | null>(null)
const rightScrollRef = ref<HTMLElement | null>(null)
let syncing = false

async function compare() {
  if (!leftText.value.trim() || !rightText.value.trim()) {
    ElMessage.warning('请输入两段文本进行对比')
    return
  }

  isComparing.value = true
  try {
    const response = await apiClient.execute('diff', {
      left_text: leftText.value,
      right_text: rightText.value
    })
    if (response.success) {
      diffResult.value = response.data.output
    }
  } catch (e: any) {
    ElMessage.error('对比失败')
  } finally {
    isComparing.value = false
  }
}

function getIndicator(type: string, side: 'left' | 'right'): string {
  if (type === 'removed' && side === 'left') return '-'
  if (type === 'added' && side === 'right') return '+'
  if (type === 'replaced') return '~'
  if (type === 'placeholder') return ''
  return ' '
}

function syncScroll(source: 'left' | 'right') {
  if (syncing) return
  syncing = true
  const leftEl = leftScrollRef.value
  const rightEl = rightScrollRef.value
  if (!leftEl || !rightEl) {
    syncing = false
    return
  }
  const maxLeft = leftEl.scrollHeight - leftEl.clientHeight || 1
  const maxRight = rightEl.scrollHeight - rightEl.clientHeight || 1
  if (source === 'left') {
    rightEl.scrollTop = (leftEl.scrollTop / maxLeft) * maxRight
  } else {
    leftEl.scrollTop = (rightEl.scrollTop / maxRight) * maxLeft
  }
  syncing = false
}
</script>

<style scoped>
.diff-panel {
  padding: 16px;
}

.diff-inputs {
  display: flex;
  gap: 16px;
  margin-bottom: 16px;
  align-items: stretch;
}

.diff-input {
  flex: 1;
}

.diff-actions {
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: 0 8px;
}

.input-header,
.output-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
  font-size: 14px;
  color: var(--text-secondary);
}

.diff-stats {
  display: flex;
  gap: 16px;
  margin-bottom: 16px;
  padding: 8px 12px;
  background: var(--bg-tertiary);
  border-radius: 4px;
  font-size: 13px;
}

.stat.added {
  color: #67c23a;
}

.stat.removed {
  color: #f56c6c;
}

.stat.unchanged {
  color: var(--text-muted);
}

.diff-outputs {
  display: flex;
  gap: 16px;
}

.diff-output {
  flex: 1;
  border: 1px solid var(--border);
  border-radius: 4px;
  overflow: hidden;
}

.output-header {
  padding: 8px 12px;
  background: var(--bg-secondary);
  border-bottom: 1px solid var(--border);
  margin: 0;
}

.output-content {
  max-height: 400px;
  overflow-y: auto;
  font-family: 'Consolas', 'Monaco', monospace;
  font-size: 13px;
  line-height: 1.6;
}

.diff-line {
  display: flex;
  padding: 1px 8px;
  min-height: 22px;
  box-sizing: border-box;
}

.diff-line.line-unchanged {
  background: transparent;
}

.diff-line.line-removed {
  background: rgba(245, 108, 108, 0.15);
}

.diff-line.line-added {
  background: rgba(103, 194, 58, 0.15);
}

.diff-line.line-replaced {
  background: rgba(230, 162, 60, 0.15);
}

.diff-line.line-placeholder {
  background: rgba(128, 128, 128, 0.08);
}

.line-indicator {
  width: 16px;
  color: var(--text-muted);
  user-select: none;
  flex-shrink: 0;
  text-align: center;
  font-weight: bold;
}

.line-removed .line-indicator {
  color: #f56c6c;
}

.line-added .line-indicator {
  color: #67c23a;
}

.line-replaced .line-indicator {
  color: #e6a23c;
}

.line-content {
  flex: 1;
  white-space: pre-wrap;
  word-break: break-all;
}

/* 字符级高亮 */
.char {
  display: inline;
}

.char-unchanged {
  color: inherit;
}

.char-removed {
  color: #f56c6c;
  background: rgba(245, 108, 108, 0.3);
  text-decoration: line-through;
}

.char-added {
  color: #67c23a;
  background: rgba(103, 194, 58, 0.3);
}

.char-placeholder {
  display: inline-block;
  width: 8px;
}

.diff-empty {
  text-align: center;
  padding: 48px;
  color: var(--text-muted);
}
</style>