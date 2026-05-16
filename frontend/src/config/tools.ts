// 工具配置 - 静态配置用于前端展示
// 实际工具从后端动态加载

export interface ToolConfig {
  id: string
  name: string
  description: string
  category: string
  icon?: string
}

export const toolConfigs: ToolConfig[] = []

export const categories = [
  { id: 'encoder', name: '编码转换' },
  { id: 'formatter', name: '格式化' },
  { id: 'text', name: '文本处理' },
  { id: 'developer', name: '开发工具' },
  { id: 'converter', name: '转换器' },
  { id: 'generator', name: '生成器' },
]
