<template>
  <q-toggle
    v-model="isDarkMode"
    @update:model-value="handleThemeToggle"
    :icon="isDarkMode ? 'dark_mode' : 'light_mode'"
    color="primary"
    keep-color
    size="md"
  >
    <q-tooltip>
      {{ isDarkMode ? 'Switch to Light Mode' : 'Switch to Dark Mode' }}
    </q-tooltip>
  </q-toggle>
</template>

<script setup>
import { computed } from 'vue'

const { primaryColor, toggleTheme } = useTheme()

const isDarkMode = computed({
  get: () => primaryColor.value === '#1d1d1d',
  set: () => {}
})

// Handle theme toggle
const handleThemeToggle = (newValue) => {
  // Only toggle if the new value is different from current state
  if (newValue !== isDarkMode.value) {
    toggleTheme()
  }
}
</script>

<style scoped>
/* Optional: Custom styling for the toggle */
.q-toggle {
  transition: all 0.3s ease;
}
</style>