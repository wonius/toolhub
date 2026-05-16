<template>
  <svg :width="size" :height="size" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    <!-- Base64 -->
    <template v-if="icon === 'base64'">
      <path d="M4 7V4h16v3M9 20h6M12 4v16" />
    </template>
    <!-- Hash -->
    <template v-else-if="icon === 'hash'">
      <line x1="4" y1="9" x2="20" y2="9" />
      <line x1="4" y1="15" x2="20" y2="15" />
      <line x1="10" y1="3" x2="8" y2="21" />
      <line x1="16" y1="3" x2="14" y2="21" />
    </template>
    <!-- URL Encode -->
    <template v-else-if="icon === 'url-encode'">
      <path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71" />
      <path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71" />
    </template>
    <!-- JSON -->
    <template v-else-if="icon === 'json'">
      <path d="M8 3H7a2 2 0 0 0-2 2v5a2 2 0 0 1-2 2 2 2 0 0 1 2 2v5c0 1.1.9 2 2 2h1" />
      <path d="M16 21h1a2 2 0 0 0 2-2v-5c0-1.1.9-2 2-2a2 2 0 0 1-2-2V5a2 2 0 0 0-2-2h-1" />
    </template>
    <!-- XML -->
    <template v-else-if="icon === 'xml'">
      <path d="M14 3v4a1 1 0 0 0 1 1h4" />
      <path d="M17 21H7a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h7l5 5v11a2 2 0 0 1-2 2z" />
      <path d="M9 9h1" /><path d="M9 13h6" /><path d="M9 17h6" />
    </template>
    <!-- SQL -->
    <template v-else-if="icon === 'sql'">
      <ellipse cx="12" cy="5" rx="9" ry="3" />
      <path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3" />
      <path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5" />
    </template>
    <!-- HTML -->
    <template v-else-if="icon === 'html'">
      <path d="M4 4l1.7 14.3L12 20l6.3-1.7L20 4H4z" />
      <path d="M8 8h8l-.5 6-3.5 1-3.5-1 .2-3.8" />
    </template>
    <!-- Prompt Compress -->
    <template v-else-if="icon === 'prompt-compress'">
      <path d="M21 8v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6" />
      <path d="M4 12V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v8" />
      <path d="M15 12h6" />
    </template>
    <!-- Diff -->
    <template v-else-if="icon === 'diff'">
      <path d="M6 3v18M18 3v18M6 12h12" />
      <rect x="2" y="3" width="4" height="18" rx="1" />
      <rect x="18" y="3" width="4" height="18" rx="1" />
    </template>
    <!-- Category: Encoder -->
    <template v-else-if="icon === 'encoder'">
      <path d="M12 2L2 7l10 5 10-5-10-5z" />
      <path d="M2 17l10 5 10-5" />
      <path d="M2 12l10 5 10-5" />
    </template>
    <!-- Category: Formatter -->
    <template v-else-if="icon === 'formatter'">
      <path d="M4 6h16M4 12h16M4 18h16" />
    </template>
    <!-- Category: Text -->
    <template v-else-if="icon === 'text'">
      <path d="M17 6.1H3M21 12.1H3M17 18.1H3" />
    </template>
    <!-- Category: Developer -->
    <template v-else-if="icon === 'developer'">
      <path d="M16 18l6-6-6-6M8 6l-6 6 6 6" />
    </template>
    <!-- Category: Converter -->
    <template v-else-if="icon === 'converter'">
      <path d="M17 3l4 4-4 4M3 11V9a4 4 0 0 1 4-4h14M7 21l-4-4 4-4M21 13v2a4 4 0 0 1-4 4H3" />
    </template>
    <!-- Category: Generator -->
    <template v-else-if="icon === 'generator'">
      <circle cx="12" cy="12" r="3" />
      <path d="M12 1v2M12 21v2M4.22 4.22l1.42 1.42M18.36 18.36l1.42 1.42M1 12h2M21 12h2M4.22 19.78l1.42-1.42M18.36 5.64l1.42-1.42" />
    </template>
    <!-- Default -->
    <template v-else>
      <circle cx="12" cy="12" r="10" />
      <path d="M12 6v6l4 2" />
    </template>
  </svg>
</template>

<script setup lang="ts">
defineProps<{
  icon: string
  size?: number
}>()
</script>