export default defineNuxtPlugin((nuxtApp) => {
  nuxtApp.provide(
    "fetchWithTimeout",
    async (url, options = {}, timeout = 60000) => {
      const controller = new AbortController();
      const timer = setTimeout(() => controller.abort(), timeout);
      // const mainStore = useMainStore();

      try {
        const fetchOptions = {
          ...options,
          signal: controller.signal,
        };

        // Make the fetch request

        return await $fetch(url, fetchOptions);
      } catch (error) {
        // Handle timeout errors
        if (error.name === "AbortError") {
          const errorMessage = "Request timed out. Please try again.";
          // mainStore.toggleShowNotification(errorMessage);
          console.error(errorMessage);
          throw new Error(errorMessage);
        }

        // Handle Nuxt's $fetch error responses
        if (error.response) {
          let errorMessage = `Request failed with status: ${error.response.status}`;

          // Try to extract error message from response
          if (error.response._data) {
            errorMessage =
              error.response._data.message ||
              error.response._data.error_description ||
              error.response._data.error ||
              errorMessage;
          }

          // mainStore.toggleShowNotification(errorMessage);
          console.error("Response error:", errorMessage);
          throw error; // Preserve the original error for more context
        }

        // Network errors or other issues
        const errorMessage =
          error.message || "An unexpected network error occurred";
        // mainStore.toggleShowNotification(errorMessage);
        console.error("Fetch error:", error);
        throw error; // Preserve the original error
      } finally {
        clearTimeout(timer);
      }
    }
  );
});
