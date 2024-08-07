import { defineStore } from 'pinia';

export const useAccountStore = defineStore('account', {
  state: () => ({
    accessToken: process.client ? localStorage.getItem('accessToken') || '' : '',
    refreshToken: process.client ? localStorage.getItem('refreshToken') || '' : '',
  }),
  actions: {
    setTokens(accessToken: string, refreshToken: string) {
      this.accessToken = accessToken;
      this.refreshToken = refreshToken;
      if (process.client) {
        localStorage.setItem('accessToken', accessToken);
        localStorage.setItem('refreshToken', refreshToken);
      }
    },
    clearTokens() {
      this.accessToken = '';
      this.refreshToken = '';
      if (process.client) {
        localStorage.removeItem('accessToken');
        localStorage.removeItem('refreshToken');
      }
    },
  },
});
