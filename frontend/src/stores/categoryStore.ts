import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { apiClient, type Tool, type Category } from '@/api'

// 分类图标映射
export const categoryIcons: Record<string, string> = {
  encoder: 'encoder',
  formatter: 'formatter',
  text: 'text',
  developer: 'developer',
  converter: 'converter',
  generator: 'generator'
}

export const useCategoryStore = defineStore('category', () => {
  const categories = ref<Category[]>([])
  const currentCategoryId = ref<string | null>(null)
  const searchQuery = ref('')
  const allTools = ref<Tool[]>([])

  const filteredTools = computed(() => {
    let tools = allTools.value

    if (currentCategoryId.value) {
      tools = tools.filter(t => t.category === currentCategoryId.value)
    }

    if (searchQuery.value) {
      const q = searchQuery.value.toLowerCase()
      tools = tools.filter(t =>
        t.name.toLowerCase().includes(q) ||
        t.description.toLowerCase().includes(q)
      )
    }

    return tools
  })

  async function fetchCategories() {
    try {
      const response = await apiClient.getCategories()
      if (response.success) {
        categories.value = response.data
      }
    } catch (e) {
      console.error('Failed to fetch categories:', e)
    }
  }

  async function fetchTools() {
    try {
      const response = await apiClient.getTools()
      if (response.success) {
        allTools.value = response.data
      }
    } catch (e) {
      console.error('Failed to fetch tools:', e)
    }
  }

  function selectCategory(categoryId: string | null) {
    currentCategoryId.value = categoryId
    searchQuery.value = ''
  }

  return {
    categories,
    currentCategoryId,
    searchQuery,
    allTools,
    filteredTools,
    fetchCategories,
    fetchTools,
    selectCategory
  }
})