# 前端架构设计

## 1. UI 布局

### 整体结构

```
+--------------------------------------------------+
|  [Logo] [Category Dropdown          ] [Settings] |  <- Header (48px)
+--------------------------------------------------+
|        |                                          |
| Tool   |         Tool Interface                   |
| List   |  +----------------------------------+    |
|        |  |  Input Panel                     |    |
| [Search]  |  +----------------------------------+    |
|        |  |                                  |    |
| [JSON] |  |  Output Panel                    |    |
| [Base] |  |                                  |    |
| [Regex]|  |                                  |    |
| [Hash] |  +----------------------------------+    |
| [... ] |                                          |
|        |  [Copy] [Clear] [Swap]      [Process]    |  <- Action Bar
+--------+------------------------------------------+
```

### 区域划分

| 区域 | 职责 | 尺寸 |
|------|------|------|
| Header | Logo、分类下拉、设置 | 48px 固定高度 |
| Sidebar | 工具列表、搜索 | 240px 固定宽度，可折叠 |
| Main | 输入区 + 输出区 + 操作栏 | 自适应剩余空间 |
| Action Bar | 通用操作按钮 | 48px 固定高度 |

### 配色方案

```css
:root {
  /* VSCode Dark Theme */
  --bg-primary: #1e1e1e;      /* 主背景 */
  --bg-secondary: #252526;    /* 侧边栏/面板背景 */
  --bg-tertiary: #2d2d2d;     /* 输入框/悬浮背景 */
  --bg-elevated: #333333;     /* 下拉菜单/弹窗 */

  --text-primary: #ffffff;    /* 主要文字 */
  --text-secondary: #cccccc;   /* 次要文字 */
  --text-muted: #808080;      /* 占位符/禁用 */

  --accent: #007acc;          /* VSCode 蓝（强调色） */
  --accent-hover: #1e8ad2;    /* 强调色悬浮 */

  --border: #3c3c3c;          /* 边框 */
  --divider: #404040;         /* 分割线 */

  --success: #4ec9b0;          /* 成功状态 */
  --warning: #dcdcaa;         /* 警告状态 */
  --error: #f14c4c;           /* 错误状态 */
}
```

### 响应式策略

| 断点 | 行为 |
|------|------|
| >= 1200px | 完整布局，侧边栏展开 |
| 768px - 1199px | 侧边栏可折叠，宽度收窄 |
| < 768px | 侧边栏完全收起为汉堡菜单，工具列表全屏 |

---

## 2. 组件架构

### 组件层次

```
App
├── AppHeader
│   ├── Logo
│   ├── CategoryDropdown
│   └── SettingsButton
│
├── ToolLayout
│   ├── ToolSidebar
│   │   ├── SearchInput
│   │   └── ToolList
│   │       └── ToolItem (repeated)
│   │
│   └── ToolMain
│       ├── ToolPanel
│       │   ├── InputSection
│       │   │   ├── InputHeader (title + collapse)
│       │   │   └── InputRenderer
│       │   │
│       │   └── OutputSection
│       │       ├── OutputHeader (title + collapse)
│       │       └── OutputRenderer
│       │
│       └── ActionBar
│           ├── CopyButton
│           ├── ClearButton
│           ├── SwapButton
│           └── ProcessButton
│
└── ToolRenderer (dynamic)
    ├── TextInput
    ├── TextArea
    ├── FileUpload
    ├── SelectDropdown
    ├── KeyValueEditor
    └── CodeEditor (Monaco)
```

### 组件职责

| 组件 | 职责 |
|------|------|
| App | 根组件，提供全局上下文 |
| AppHeader | 顶部导航，分类切换入口 |
| ToolLayout | 整体布局容器，管理侧边栏状态 |
| ToolSidebar | 工具列表容器，包含搜索 |
| ToolList | 工具列表渲染，数据驱动 |
| ToolPanel | 单个工具的输入输出容器 |
| ToolRenderer | 根据工具配置动态渲染表单 |
| ActionBar | 通用操作按钮（复制、清除、交换、运行） |

### 文件结构

```
src/
├── components/
│   ├── layout/
│   │   ├── AppHeader.vue
│   │   ├── ToolLayout.vue
│   │   └── ToolSidebar.vue
│   │
│   ├── tool/
│   │   ├── ToolPanel.vue
│   │   ├── ToolList.vue
│   │   ├── ToolItem.vue
│   │   ├── ActionBar.vue
│   │   └── ToolRenderer.vue
│   │
│   └── inputs/
│       ├── TextInput.vue
│       ├── TextArea.vue
│       ├── FileUpload.vue
│       ├── SelectDropdown.vue
│       ├── KeyValueEditor.vue
│       └── CodeEditor.vue
│
├── stores/
│   ├── toolStore.ts      # 工具状态（当前工具、输入、输出）
│   └── categoryStore.ts  # 分类状态（分类列表、当前分类）
│
├── config/
│   └── tools.ts          # 工具配置清单
│
└── composables/
    ├── useTool.ts         # 工具通用逻辑
    └── useKeyboard.ts     # 快捷键逻辑
```

---

## 3. 工具渲染机制

### 配置驱动架构

每个工具通过配置对象定义，不存在硬编码的工具特定组件。

```typescript
// 工具配置结构
interface ToolConfig {
  id: string;
  name: string;
  description: string;
  category: string;
  icon?: string;

  input: {
    type: 'text' | 'textarea' | 'code' | 'file' | 'select' | 'key-value';
    label?: string;
    placeholder?: string;
    defaultValue?: any;
    options?: { label: string; value: string }[];  // for select
    accepts?: string[];  // for file
    language?: string;   // for code editor
    rows?: number;       // for textarea
  };

  output: {
    type: 'text' | 'textarea' | 'code' | 'download';
    label?: string;
    language?: string;
    downloadable?: boolean;
    filename?: string;
  };

  // 处理函数 ID，指向后端或工具函数
  processor: string;

  // 是否在输入变化时自动处理
  autoProcess?: boolean;
}
```

### 示例工具配置

```typescript
// JSON 格式化工具
{
  id: 'json-format',
  name: 'JSON 格式化',
  description: '格式化 JSON 字符串',
  category: 'coder',
  icon: 'code',

  input: {
    type: 'textarea',
    label: '输入 JSON',
    placeholder: '粘贴 JSON 字符串...',
    rows: 10
  },

  output: {
    type: 'code',
    label: '格式化结果',
    language: 'json',
    downloadable: true,
    filename: 'formatted.json'
  },

  processor: 'json.format',
  autoProcess: false
}
```

```typescript
// Base64 编码工具
{
  id: 'base64-encode',
  name: 'Base64 编码',
  description: '字符串 Base64 编码/解码',
  category: 'encoder',

  input: {
    type: 'textarea',
    label: '输入',
    rows: 6
  },

  output: {
    type: 'textarea',
    label: '输出'
  },

  processor: 'base64.encode'
}
```

### ToolRenderer 渲染逻辑

```typescript
// ToolRenderer.vue
<template>
  <div class="tool-renderer">
    <component
      :is="getInputComponent(input.type)"
      v-model="inputValue"
      v-bind="input.props"
    />
  </div>
</template>

<script setup lang="ts">
const componentMap = {
  text: resolveComponent('TextInput'),
  textarea: resolveComponent('TextArea'),
  code: resolveComponent('CodeEditor'),
  file: resolveComponent('FileUpload'),
  select: resolveComponent('SelectDropdown'),
  'key-value': resolveComponent('KeyValueEditor')
}

function getInputComponent(type: string) {
  return componentMap[type] || componentMap.text
}
</script>
```

---

## 4. 状态管理

### Pinia Store 设计

```typescript
// stores/toolStore.ts
import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useToolStore = defineStore('tool', () => {
  // 状态
  const currentToolId = ref<string | null>(null)
  const inputValue = ref<any>(null)
  const outputValue = ref<any>(null)
  const isProcessing = ref(false)
  const error = ref<string | null>(null)

  // 当前工具配置
  const currentTool = computed(() => {
    return toolConfigs.find(t => t.id === currentToolId.value)
  })

  // 操作
  function selectTool(toolId: string) {
    currentToolId.value = toolId
    inputValue.value = currentTool.value?.input.defaultValue ?? null
    outputValue.value = null
    error.value = null
  }

  async function process() {
    if (!currentTool.value) return

    isProcessing.value = true
    error.value = null

    try {
      const result = await invokeProcessor(currentTool.value.processor, inputValue.value)
      outputValue.value = result
    } catch (e) {
      error.value = e.message
    } finally {
      isProcessing.value = false
    }
  }

  function clear() {
    inputValue.value = currentTool.value?.input.defaultValue ?? null
    outputValue.value = null
    error.value = null
  }

  function swap() {
    if (outputValue.value !== null) {
      inputValue.value = outputValue.value
      outputValue.value = null
    }
  }

  return {
    currentToolId,
    currentTool,
    inputValue,
    outputValue,
    isProcessing,
    error,
    selectTool,
    process,
    clear,
    swap
  }
})
```

```typescript
// stores/categoryStore.ts
import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useCategoryStore = defineStore('category', () => {
  // 状态
  const categories = ref<Category[]>([])
  const currentCategoryId = ref<string | null>(null)
  const searchQuery = ref('')

  // 计算：当前分类下的工具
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

  // 操作
  function selectCategory(categoryId: string | null) {
    currentCategoryId.value = categoryId
    searchQuery.value = ''
  }

  return {
    categories,
    currentCategoryId,
    searchQuery,
    filteredTools,
    selectCategory
  }
})
```

### Store 交互关系

```
user action
    │
    ▼
categoryStore.selectCategory()
    │
    ▼
toolStore.selectTool(toolId)
    │
    ▼
ToolPanel renders with new tool config
    │
    ▼
user inputs data → toolStore.inputValue
    │
    ▼
user clicks Process → toolStore.process()
    │
    ▼
output rendered → toolStore.outputValue
```

---

## 5. 工具分类

### 分类结构

```typescript
interface Category {
  id: string;
  name: string;
  icon: string;
  order: number;
}

const categories: Category[] = [
  { id: 'coder', name: '编程', icon: 'code', order: 1 },
  { id: 'encoder', name: '编码', icon: 'lock', order: 2 },
  { id: 'converter', name: '转换', icon: 'swap', order: 3 },
  { id: 'generator', name: '生成', icon: 'plus', order: 4 },
  { id: 'formatter', name: '格式化', icon: 'align-left', order: 5 },
  { id: 'tester', name: '测试', icon: 'check', order: 6 },
  { id: 'utility', name: '实用', icon: 'tool', order: 7 }
]
```

### 分类下拉组件

```vue
<!-- AppHeader/CategoryDropdown.vue -->
<template>
  <el-dropdown trigger="click" @command="handleCommand">
    <button class="category-trigger">
      <span class="category-icon">
        <component :is="currentCategory?.icon || 'Menu'" />
      </span>
      <span>{{ currentCategory?.name || '全部分类' }}</span>
      <el-icon><ArrowDown /></el-icon>
    </button>

    <template #dropdown>
      <el-dropdown-menu>
        <el-dropdown-item command="">
          <span>全部分类</span>
        </el-dropdown-item>
        <el-dropdown-item
          v-for="cat in categories"
          :key="cat.id"
          :command="cat.id"
        >
          <el-icon><component :is="cat.icon" /></el-icon>
          <span>{{ cat.name }}</span>
        </el-dropdown-item>
      </el-dropdown-menu>
    </template>
  </el-dropdown>
</template>
```

### 工具列表渲染

```vue
<!-- ToolList.vue -->
<template>
  <div class="tool-list">
    <el-scrollbar>
      <div
        v-for="tool in filteredTools"
        :key="tool.id"
        class="tool-item"
        :class="{ active: tool.id === currentToolId }"
        @click="selectTool(tool.id)"
      >
        <el-icon class="tool-icon">
          <component :is="tool.icon || 'Tool'" />
        </el-icon>
        <div class="tool-info">
          <span class="tool-name">{{ tool.name }}</span>
          <span class="tool-desc">{{ tool.description }}</span>
        </div>
      </div>
    </el-scrollbar>
  </div>
</template>
```

---

## 6. 交互规范

### 键盘快捷键

| 快捷键 | 功能 | 作用域 |
|--------|------|--------|
| `Ctrl/Cmd + Enter` | 执行处理 | 全局 |
| `Ctrl/Cmd + L` | 清空输入/输出 | 全局 |
| `Ctrl/Cmd + Shift + C` | 复制输出 | 全局 |
| `Ctrl/Cmd + K` | 聚焦搜索框 | 侧边栏 |
| `Ctrl/Cmd + B` | 切换侧边栏 | 全局 |
| `Escape` | 关闭下拉/弹窗 | 全局 |
| `Tab` | 焦点移到下一个输入 | ToolPanel |
| `Shift + Tab` | 焦点移到上一个输入 | ToolPanel |
| `↑ / ↓` | 在工具列表中导航 | 侧边栏 |
| `Enter` | 选中当前工具 | 侧边栏 |

### 焦点管理

```typescript
// composables/useKeyboard.ts
export function useKeyboard() {
  const toolStore = useToolStore()

  function handleGlobalKeydown(e: KeyboardEvent) {
    const isMac = navigator.platform.includes('Mac')
    const modifier = isMac ? e.metaKey : e.ctrlKey

    // Ctrl/Cmd + Enter → 执行
    if (modifier && e.key === 'Enter') {
      e.preventDefault()
      toolStore.process()
    }

    // Ctrl/Cmd + L → 清空
    if (modifier && e.key === 'l') {
      e.preventDefault()
      toolStore.clear()
    }

    // Ctrl/Cmd + B → 切换侧边栏
    if (modifier && e.key === 'b') {
      e.preventDefault()
      toggleSidebar()
    }
  }

  onMounted(() => {
    window.addEventListener('keydown', handleGlobalKeydown)
  })

  onUnmounted(() => {
    window.removeEventListener('keydown', handleGlobalKeydown)
  })
}
```

### 工具面板交互

```vue
<!-- ToolPanel.vue -->
<template>
  <div class="tool-panel" @keydown="handlePanelKeydown">
    <!-- 输入区 -->
    <section class="panel-section input-section" ref="inputSectionRef">
      <header class="section-header">
        <span>{{ tool.input.label || '输入' }}</span>
        <el-button
          v-if="inputValue"
          text
          size="small"
          @click="inputValue = ''"
        >
          清空
        </el-button>
      </header>
      <ToolRenderer
        v-model="inputValue"
        :config="tool.input"
        @update:modelValue="onInputChange"
      />
    </section>

    <!-- 交换按钮 -->
    <div class="swap-divider" v-if="outputValue !== null">
      <el-button circle @click="swap">
        <el-icon><Swap /></el-icon>
      </el-button>
    </div>

    <!-- 输出区 -->
    <section class="panel-section output-section" v-if="outputValue !== null">
      <header class="section-header">
        <span>{{ tool.output.label || '输出' }}</span>
        <el-button text size="small" @click="copy">
          <el-icon><Copy /></el-icon>
          复制
        </el-button>
      </header>
      <OutputRenderer
        :value="outputValue"
        :config="tool.output"
      />
    </section>

    <!-- 错误提示 -->
    <el-alert
      v-if="error"
      type="error"
      :closable="false"
      class="error-alert"
    >
      {{ error }}
    </el-alert>
  </div>
</template>
```

### 自动处理模式

部分工具支持输入变化时自动处理（如实时预览）：

```typescript
// 工具配置添加 autoProcess: true
{
  id: 'regex-tester',
  name: '正则测试',
  autoProcess: true,  // 输入变化时自动处理
  // ...
}

// ToolPanel 中监听输入变化
watch(inputValue, async (newVal) => {
  if (tool.value?.autoProcess && newVal) {
    debounceProcess()
  }
})
```

### 右键菜单

```typescript
// ToolPanel 右键菜单
const contextMenuItems = [
  { label: '复制', icon: 'Copy', action: copy },
  { label: '清空', icon: 'Delete', action: clear },
  { type: 'divider' },
  { label: '交换输入输出', icon: 'Swap', action: swap }
]
```

---

## 附录

### 工具配置清单结构

```typescript
// config/tools.ts
export const toolConfigs: ToolConfig[] = [
  // 编程类
  { id: 'json-format', name: 'JSON 格式化', ... },
  { id: 'json-validate', name: 'JSON 校验', ... },
  { id: 'xml-format', name: 'XML 格式化', ... },
  { id: 'yaml-format', name: 'YAML 格式化', ... },

  // 编码类
  { id: 'base64-encode', name: 'Base64 编码', ... },
  { id: 'base64-decode', name: 'Base64 解码', ... },
  { id: 'url-encode', name: 'URL 编码', ... },
  { id: 'html-encode', name: 'HTML 实体编码', ... },

  // 转换类
  { id: 'timestamp-convert', name: '时间戳转换', ... },
  { id: 'case-convert', name: '大小写转换', ... },
  { id: 'color-convert', name: '颜色格式转换', ... },

  // ... 更多工具
]

export const categories: Category[] = [
  { id: 'coder', name: '编程', icon: 'Code', order: 1 },
  { id: 'encoder', name: '编码', icon: 'Lock', order: 2 },
  { id: 'converter', name: '转换', icon: 'Swap', order: 3 },
  { id: 'generator', name: '生成', icon: 'Plus', order: 4 },
  { id: 'formatter', name: '格式化', icon: 'AlignLeft', order: 5 },
  { id: 'tester', name: '测试', icon: 'Check', order: 6 },
  { id: 'utility', name: '实用', icon: 'Tool', order: 7 }
]
```

### 技术栈选型

| 类别 | 技术 | 理由 |
|------|------|------|
| 框架 | Vue 3 + Composition API | 轻量、响应式、生态成熟 |
| UI 库 | Element Plus | VSCode 风格适配、对 Vue3 支持好 |
| 状态管理 | Pinia | Vue3 官方推荐、TypeScript 支持好 |
| 代码编辑器 | Monaco Editor | VSCode 同款编辑器、功能强大 |
| 构建工具 | Vite | 快速、轻量、开发体验好 |
