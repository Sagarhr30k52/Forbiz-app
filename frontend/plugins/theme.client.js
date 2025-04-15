import { defineNuxtPlugin } from '#app'
import { useTheme } from '~/composables/useTheme'

export default defineNuxtPlugin(() => {
  // This ensures theme is applied and reactive on app start
  useTheme()
})
