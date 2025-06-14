import { defineNuxtPlugin } from '#app'
import { Dark } from 'quasar'

export default defineNuxtPlugin(() => {
  // Run only on client
  if (process.client) {
    const saved = localStorage.getItem('dark-mode')

    if (saved !== null) {
      Dark.set(saved === 'true')
    } else {
      // Optional: set based on system theme if no preference saved
      Dark.set(window.matchMedia('(prefers-color-scheme: dark)').matches)
    }
  }
})
