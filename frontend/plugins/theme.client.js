export default defineNuxtPlugin(() => {
  // This plugin runs only on client side
  // It ensures theme is applied as soon as possible
  
  const STORAGE_KEY = "theme-colors";
  
  const getStoredColors = () => {
    try {
      const stored = localStorage.getItem(STORAGE_KEY);
      if (stored) {
        const parsed = JSON.parse(stored);
        if (parsed.primary && parsed.secondary) return parsed;
      }
    } catch (e) {
      console.error("Failed to load theme colors from localStorage:", e);
    }

    return {
      primary: "#f5f5f5",
      secondary: "#1d1d1d",
    };
  };

  // Apply theme immediately to prevent flash
  const { primary, secondary } = getStoredColors();
  
  // Set CSS custom properties
  document.documentElement.style.setProperty('--q-primary', primary);
  document.documentElement.style.setProperty('--q-secondary', secondary);
  
  // Also set a theme class for additional styling if needed
  const isDark = primary === "#1d1d1d";
  document.documentElement.classList.toggle('dark-theme', isDark);
  document.documentElement.classList.toggle('light-theme', !isDark);
});