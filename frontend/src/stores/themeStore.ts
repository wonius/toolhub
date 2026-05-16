import { defineStore } from 'pinia'
import { ref, watch } from 'vue'

export type Theme = 'dark' | 'light' | 'ocean' | 'forest'

const themes: Record<Theme, Record<string, string>> = {
  dark: {
    '--bg-primary': '#1e1e1e',
    '--bg-secondary': '#252526',
    '--bg-tertiary': '#2d2d2d',
    '--bg-elevated': '#333333',
    '--text-primary': '#ffffff',
    '--text-secondary': '#cccccc',
    '--text-muted': '#808080',
    '--accent': '#007acc',
    '--accent-hover': '#1e8ad2',
    '--border': '#3c3c3c',
    '--success': '#4ec9b0',
    '--warning': '#dcdcaa',
    '--error': '#f14c4c',
  },
  light: {
    '--bg-primary': '#ffffff',
    '--bg-secondary': '#f5f5f5',
    '--bg-tertiary': '#e8e8e8',
    '--bg-elevated': '#ffffff',
    '--text-primary': '#1e1e1e',
    '--text-secondary': '#666666',
    '--text-muted': '#999999',
    '--accent': '#0066cc',
    '--accent-hover': '#0052a3',
    '--border': '#d9d9d9',
    '--success': '#52c41a',
    '--warning': '#faad14',
    '--error': '#ff4d4f',
  },
  ocean: {
    '--bg-primary': '#0a1929',
    '--bg-secondary': '#0d2137',
    '--bg-tertiary': '#132f4c',
    '--bg-elevated': '#1a3a5c',
    '--text-primary': '#e6f1ff',
    '--text-secondary': '#8b98a8',
    '--text-muted': '#5c7080',
    '--accent': '#0097ff',
    '--accent-hover': '#33adff',
    '--border': '#1e3a5f',
    '--success': '#00d9ff',
    '--warning': '#ffd700',
    '--error': '#ff6b6b',
  },
  forest: {
    '--bg-primary': '#1a1f16',
    '--bg-secondary': '#232920',
    '--bg-tertiary': '#2d352a',
    '--bg-elevated': '#384038',
    '--text-primary': '#e8f0e8',
    '--text-secondary': '#a0b0a0',
    '--text-muted': '#6a7a6a',
    '--accent': '#7cb342',
    '--accent-hover': '#9ccc65',
    '--border': '#3a453a',
    '--success': '#66bb6a',
    '--warning': '#ffca28',
    '--error': '#ef5350',
  }
}

export const useThemeStore = defineStore('theme', () => {
  const currentTheme = ref<Theme>('dark')

  function setTheme(theme: Theme) {
    currentTheme.value = theme
    applyTheme(theme)
    localStorage.setItem('toolhub-theme', theme)
  }

  function applyTheme(theme: Theme) {
    const root = document.documentElement
    const vars = themes[theme]
    for (const [key, value] of Object.entries(vars)) {
      root.style.setProperty(key, value)
    }
  }

  // 初始化
  function init() {
    const saved = localStorage.getItem('toolhub-theme') as Theme | null
    if (saved && themes[saved]) {
      setTheme(saved)
    } else {
      applyTheme(currentTheme.value)
    }
  }

  return {
    currentTheme,
    setTheme,
    init
  }
})