import { defineStore } from "pinia";

export const useAccountStore = defineStore("account", {
  state: () => ({
    accessToken: import.meta.client ? localStorage.getItem("accessToken") || "" : "",
    refreshToken: import.meta.client ? localStorage.getItem("refreshToken") || "" : "",
  }),

  actions: {
    // ✅ Store tokens in state + localStorage
    setTokens(accessToken, refreshToken) {
      this.accessToken = accessToken;
      this.refreshToken = refreshToken;
      if (import.meta.client) {
        localStorage.setItem("accessToken", accessToken);
        localStorage.setItem("refreshToken", refreshToken);
      }
    },

    // ✅ Clear tokens from state + localStorage
    clearTokens() {
      this.accessToken = "";
      this.refreshToken = "";
      if (import.meta.client) {
        localStorage.removeItem("accessToken");
        localStorage.removeItem("refreshToken");
      }
    },

    // ✅ Register user using composable method
    async submitRegistrationForm(data) {
      const response = await registerUser(data); // Call the function directly
      return response;
    },
  },
});
