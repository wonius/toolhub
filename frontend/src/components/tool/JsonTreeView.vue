<template>
  <div class="json-tree-view">
    <div class="tree-node" :style="{ paddingLeft: depth * 20 + 'px' }">
      <span v-if="isExpandable" class="toggle" @click="toggle">
        <span v-if="expanded">▼</span>
        <span v-else>▶</span>
      </span>
      <span v-else class="toggle-placeholder"></span>

      <span v-if="keyName !== null" class="key">{{ keyName }}<span class="colon">: </span></span>

      <template v-if="isObject(data)">
        <span class="bracket">{{ '{' }}<span v-if="!expanded" class="count">{{ Object.keys(data).length }} 项</span></span>
        <div v-if="expanded" class="children">
          <JsonTreeView
            v-for="(val, k) in data"
            :key="k"
            :data="val"
            :key-name="k"
            :depth="depth + 1"
          />
        </div>
        <div v-if="expanded" :style="{ paddingLeft: depth * 20 + 'px' }" class="closing-bracket">{{ '}' }}</div>
      </template>

      <template v-else-if="Array.isArray(data)">
        <span class="bracket">[<span v-if="!expanded" class="count">{{ data.length }} 项</span></span>
        <div v-if="expanded" class="children">
          <JsonTreeView
            v-for="(item, idx) in data"
            :key="idx"
            :data="item"
            :key-name="idx"
            :depth="depth + 1"
          />
        </div>
        <div v-if="expanded" :style="{ paddingLeft: depth * 20 + 'px' }" class="closing-bracket">]</div>
      </template>

      <span v-else class="value" :class="valueType">{{ formatPrimitive(data) }}</span>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'

const props = defineProps<{
  data: any
  keyName?: string | number | null
  depth?: number
}>()

const expanded = ref(props.depth! < 2)

function isObject(val: any): val is Record<string, any> {
  return val !== null && typeof val === 'object' && !Array.isArray(val)
}

const isExpandable = computed(() => {
  if (props.data === null) return false
  return typeof props.data === 'object'
})

function toggle() {
  expanded.value = !expanded.value
}

const valueType = computed(() => {
  const d = props.data
  if (d === null) return 'null'
  if (typeof d === 'boolean') return 'boolean'
  if (typeof d === 'number') return 'number'
  if (typeof d === 'string') return 'string'
  return ''
})

function formatPrimitive(val: any): string {
  if (val === null) return 'null'
  if (typeof val === 'string') return `"${val}"`
  return String(val)
}
</script>

<style scoped>
.json-tree-view {
  font-family: 'Consolas', 'Monaco', monospace;
  font-size: 13px;
  line-height: 1.6;
  user-select: text;
}

.tree-node {
  display: flex;
  align-items: flex-start;
  flex-wrap: nowrap;
}

.toggle {
  cursor: pointer;
  width: 14px;
  flex-shrink: 0;
  font-size: 10px;
  color: var(--text-muted);
  user-select: none;
}

.toggle:hover {
  color: var(--accent);
}

.toggle-placeholder {
  width: 14px;
  flex-shrink: 0;
}

.key {
  color: #569cd6;
  flex-shrink: 0;
}

.colon {
  color: var(--text-primary);
}

.bracket {
  color: var(--text-primary);
}

.count {
  font-size: 11px;
  color: var(--text-muted);
  margin-left: 4px;
}

.children {
  width: 100%;
}

.closing-bracket {
  color: var(--text-primary);
}

.value {
  word-break: break-all;
}

.value.string {
  color: #ce9178;
}

.value.number {
  color: #b5cea8;
}

.value.boolean {
  color: #569cd6;
}

.value.null {
  color: var(--text-muted);
  font-style: italic;
}
</style>
