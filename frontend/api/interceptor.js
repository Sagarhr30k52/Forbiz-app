// ~/utils/interceptor.js or ~/composables/interceptor.js

import { useAccountStore } from '~/store/accounts';

export const useLandingApi = () => {
  const baseUrl = 'http://localhost:8000/';
  const accountStore = useAccountStore();

  const login = async (credentials: { username: string; password: string }) => {
    const response = await $fetch(`${baseUrl}accounts/login/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(credentials),
    });

    if (response?.tokens?.access) {
      accountStore.setTokens(response.tokens.access, response.tokens.refresh);
    }

    return response;
  };

  const apiCall = async (
    endpoint: string,
    options: { method?: string; body?: any; headers?: any } = {}
  ) => {
    const token = accountStore.accessToken;
    const headers = {
      ...options.headers,
      Authorization: `Bearer ${token}`,
    };

    try {
      const response = await $fetch(`${baseUrl}${endpoint}`, {
        ...options,
        headers,
      });
      return response;
    } catch (error) {
      console.error('API call failed', error);
      throw error;
    }
  };

  const logout = () => {
    accountStore.clearTokens();
  };

  return {
    login,
    logout,
    apiCall,
  };
};