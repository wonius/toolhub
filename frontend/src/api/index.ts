import axios from 'axios'
import { ref } from 'vue'

const api = axios.create({
  baseURL: '/api/v1',
  timeout: 30000
})

export const isLoading = ref(false)

api.interceptors.request.use((config) => {
  isLoading.value = true
  return config
})

api.interceptors.response.use(
  (response) => {
    isLoading.value = false
    return response.data
  },
  (error) => {
    isLoading.value = false
    return Promise.reject(error)
  }
)

export interface Tool {
  id: string
  name: string
  description: string
  category: string
  input_schema: any
  output_schema: any
}

export interface Category {
  id: string
  name: string
}

export const apiClient = {
  getTools: () => api.get<{ success: boolean; data: Tool[] }>('/tools'),
  getTool: (id: string) => api.get<{ success: boolean; data: Tool }>(`/tools/${id}`),
  getCategories: () => api.get<{ success: boolean; data: Category[] }>('/categories'),
  execute: (toolId: string, params: any, options?: any) =>
    api.post<{ success: boolean; data: { output: any; execution_time_ms: number } }>(
      `/tools/${toolId}/execute`,
      { params, options }
    )
}

export default apiClient
