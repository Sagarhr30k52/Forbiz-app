import { ref, watch, onMounted } from "vue";
import { useQuasar } from "quasar";

const STORAGE_KEY = "theme-colors";

const getStoredColors = () => {
  // Only access localStorage on client side
  if (process.client) {
    try {
      const stored = localStorage.getItem(STORAGE_KEY);
      if (stored) {
        const parsed = JSON.parse(stored);
        if (parsed.primary && parsed.secondary) return parsed;
      }
    } catch (e) {
      console.error("Failed to load theme colors from localStorage:", e);
    }
  }

  // Default theme colors
  return {
    primary: "#f5f5f5",
    secondary: "#1d1d1d",
  };
};

export const useTheme = () => {
  const $q = useQuasar();

  const { primary, secondary } = getStoredColors();

  const primaryColor = ref(primary);
  const secondaryColor = ref(secondary);
  const isInitialized = ref(false);

  const applyTheme = () => {
    // Only apply theme on client side and when Quasar is properly initialized
    if (process.client && $q && $q.config && $q.config.brand) {
      $q.config.brand.primary = primaryColor.value;
      $q.config.brand.secondary = secondaryColor.value;
      
      // Also update CSS custom properties for more reliable theming
      document.documentElement.style.setProperty('--q-primary', primaryColor.value);
      document.documentElement.style.setProperty('--q-secondary', secondaryColor.value);
    }
  };

  const saveToStorage = () => {
    if (process.client) {
      try {
        localStorage.setItem(
          STORAGE_KEY,
          JSON.stringify({
            primary: primaryColor.value,
            secondary: secondaryColor.value,
          })
        );
      } catch (e) {
        console.error("Failed to save theme colors to localStorage:", e);
      }
    }
  };

  const toggleTheme = () => {
    const temp = primaryColor.value;
    primaryColor.value = secondaryColor.value;
    secondaryColor.value = temp;

    applyTheme();
    saveToStorage();
  };

  // Initialize theme on client side
  onMounted(() => {
    // Ensure Quasar is ready
    if ($q && $q.config && $q.config.brand) {
      isInitialized.value = true;
      applyTheme();
    }
  });

  // Watchers for manual updates (only after initialization)
  watch(primaryColor, () => {
    if (isInitialized.value) {
      applyTheme();
      saveToStorage();
    }
  });

  watch(secondaryColor, () => {
    if (isInitialized.value) {
      applyTheme();
      saveToStorage();
    }
  });

  return {
    primaryColor,
    secondaryColor,
    toggleTheme,
    isInitialized,
  };
};