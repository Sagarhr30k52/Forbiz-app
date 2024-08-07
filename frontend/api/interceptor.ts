import { useAccountStore } from '~/store/accounts';
import { useNuxtApp } from '#app';

interface Credentials {
  username: string;
  password: string;
}

interface LoginResponse {
  accessToken: string;
  refreshToken: string;
}

export const useLandingApi = () => {
  const baseUrl ="http://localhost:8000/";
  const accountStore = useAccountStore();

  const login = async (credentials: Credentials): Promise<any> => {
    const response = await $fetch(`${baseUrl}accounts/login/`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(credentials),
    });
    console.log(response,"response")
    if (response && response?.tokens &&  response?.tokens?.access) {
      accountStore.setTokens(response?.tokens?.access, response?.tokens?.refresh);
    }
    return response;
  };

  const logout = () => {
    accountStore.clearTokens();
  };

  const apiCall = async (endpoint: string, options: any) => {
    try {
      const response = await $fetch(endpoint, options);
      return response;
    } catch (error) {
      console.error("API call failed", error);
      throw error;
    }
  };

  return {
    login,
    logout,
    apiCall,
  };
};
