import { defineStore } from 'pinia'
import { ref, watch } from 'vue'
import { apiClient, type Tool } from '@/api'

export const useToolStore = defineStore('tool', () => {
  const currentToolId = ref<string | null>(null)
  const currentTool = ref<Tool | null>(null)
  const formData = ref<Record<string, any>>({})
  const outputValue = ref<any>(null)
  const isProcessing = ref(false)
  const error = ref<string | null>(null)
  const executionTime = ref<number | null>(null)

  // 当前工具变更时，初始化 formData
  watch(currentToolId, async (toolId) => {
    if (toolId) {
      const { useCategoryStore } = await import('./categoryStore')
      const categoryStore = useCategoryStore()
      currentTool.value = categoryStore.allTools.find(t => t.id === toolId) || null
      if (currentTool.value?.input_schema?.properties) {
        const props = currentTool.value.input_schema.properties
        const newFormData: Record<string, any> = {}
        for (const [key, prop] of Object.entries(props)) {
          const propDef = prop as any
          // 如果有 enum 且没有默认值，默认选中第一个选项
          if (propDef.enum && !propDef.default) {
            newFormData[key] = propDef.enum[0]
          } else {
            newFormData[key] = propDef.default ?? null
          }
        }
        formData.value = newFormData
      } else {
        formData.value = { content: '' }
      }
    } else {
      currentTool.value = null
      formData.value = {}
    }
    outputValue.value = null
    error.value = null
    executionTime.value = null
  })

  async function process() {
    if (!currentToolId.value || Object.keys(formData.value).length === 0) return

    isProcessing.value = true
    error.value = null

    try {
      const response = await apiClient.execute(currentToolId.value, formData.value)
      if (response.success) {
        // 如果 output 是 {"result": "..."} 结构，提取 result
        const output = response.data.output
        outputValue.value = typeof output === 'object' && 'result' in output ? output.result : output
        executionTime.value = response.data.execution_time_ms
      }
    } catch (e: any) {
      error.value = e.response?.data?.error?.message || '处理失败'
    } finally {
      isProcessing.value = false
    }
  }

  function clear() {
    if (currentTool.value?.input_schema?.properties) {
      const props = currentTool.value.input_schema.properties
      for (const [key, prop] of Object.entries(props)) {
        formData.value[key] = (prop as any).default ?? null
      }
    }
    outputValue.value = null
    error.value = null
    executionTime.value = null
  }

  function swap() {
    if (outputValue.value !== null) {
      formData.value = { content: outputValue.value }
      outputValue.value = null
    }
  }

  function selectTool(toolId: string) {
    currentToolId.value = toolId
  }

  return {
    currentToolId,
    currentTool,
    formData,
    outputValue,
    isProcessing,
    error,
    executionTime,
    process,
    clear,
    swap,
    selectTool
  }
})
