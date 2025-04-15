import { ref, watch } from "vue";
import { useQuasar } from "quasar";

const STORAGE_KEY = "theme-colors";

const getStoredColors = () => {
  try {
    const stored = localStorage.getItem(STORAGE_KEY);
    if (stored) {
      const parsed = JSON.parse(stored);
      if (parsed.primary && parsed.secondary) return parsed;
    } else {
      return {
        primary: "#f5f5f5",
        secondary: "#1d1d1d",
        // primary2: "#fafafa",
        // secondary2: "#212121",
      };
    }
  } catch (e) {
    console.error("Failed to load theme colors from localStorage:", e);
  }

  return {
    primary: "#f5f5f5",
    secondary: "#1d1d1d",
    // primary2: "#fafafa",
    // secondary2: "#212121",
  };
};

export const useTheme = () => {
  const $q = useQuasar();

  const { primary, secondary } = getStoredColors();

  const primaryColor = ref(primary);
  const secondaryColor = ref(secondary);

  const applyTheme = () => {
    $q.config.brand.primary = primaryColor.value;
    $q.config.brand.secondary = secondaryColor.value;
  };

  const saveToStorage = () => {
    localStorage.setItem(
      STORAGE_KEY,
      JSON.stringify({
        primary: primaryColor.value,
        secondary: secondaryColor.value,
      })
    );
  };

  const toggleTheme = () => {
    const temp = primaryColor.value;
    primaryColor.value = secondaryColor.value;
    secondaryColor.value = temp;

    applyTheme();
    saveToStorage();
  };

  // Watchers for manual updates (optional but good for reactivity)
  watch(primaryColor, () => {
    applyTheme();
    saveToStorage();
  });

  watch(secondaryColor, () => {
    applyTheme();
    saveToStorage();
  });

  // Apply on first load
  applyTheme();

  return {
    primaryColor,
    secondaryColor,
    toggleTheme,
  };
};
