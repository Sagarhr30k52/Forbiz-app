import { defineStore } from "pinia";
const registrationApi = useRegisterUser();
// TODO: Fix this later

// export const useAccountStore = defineStore("account", {
//   state: () => ({
//     accessToken: process.client
//       ? localStorage.getItem("accessToken") || ""
//       : "",
//     refreshToken: process.client
//       ? localStorage.getItem("refreshToken") || ""
//       : "",
//   }),
//   actions: {
//     setTokens(accessToken: string, refreshToken: string) {
//       this.accessToken = accessToken;
//       this.refreshToken = refreshToken;
//       if (process.client) {
//         localStorage.setItem("accessToken", accessToken);
//         localStorage.setItem("refreshToken", refreshToken);
//       }
//     },
//     clearTokens() {
//       this.accessToken = "";
//       this.refreshToken = "";
//       if (process.client) {
//         localStorage.removeItem("accessToken");
//         localStorage.removeItem("refreshToken");
//       }
//     },
    
//   },
// });


export const useAccountStore = defineStore("account", {
  state: () => ({
    accessToken: process.client ? localStorage.getItem("accessToken") || "" : "",
    refreshToken: process.client ? localStorage.getItem("refreshToken") || "" : "",
  }),
  actions: {
    setTokens(accessToken: string, refreshToken: string) {
      this.accessToken = accessToken;
      this.refreshToken = refreshToken;
      if (process.client) {
        localStorage.setItem("accessToken", accessToken);
        localStorage.setItem("refreshToken", refreshToken);
      }
    },
    clearTokens() {
      this.accessToken = "";
      this.refreshToken = "";
      if (process.client) {
        localStorage.removeItem("accessToken");
        localStorage.removeItem("refreshToken");
      }
    },
    async submitRegistrationForm(data) {
      const response = await registrationApi.registerUser(data);
      if (response) {
        return response;
      }
    },
  },
});
