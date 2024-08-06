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
  const baseUrl = "";
  const accountStore = useAccountStore();
  const { $fetch } = useNuxtApp();

  const setInterceptor = () => {
    $fetch.options.before = async (options: any) => {
      if (accountStore.accessToken) {
        options.headers = {
          ...options.headers,
          Authorization: `Bearer ${accountStore.accessToken}`,
        };
      }
    };

    $fetch.options.onResponseError = async ({ request, response, options }: any) => {
      if (response.status === 401 && accountStore.refreshToken) {
        const newAccessToken = await refreshToken();
        if (newAccessToken) {
          accountStore.setTokens(newAccessToken, accountStore.refreshToken);
          options.headers.Authorization = `Bearer ${newAccessToken}`;
          return $fetch(request, options);
        } else {
          accountStore.clearTokens();
        }
      }
      return response;
    };
  };

  const refreshToken = async (): Promise<string | null> => {
    try {
      const response = await $fetch(`${baseUrl}auth/refresh/`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ refresh: accountStore.refreshToken }),
      });
      return response.accessToken;
    } catch (error) {
      console.error("Failed to refresh token", error);
      return null;
    }
  };

  const login = async (credentials: Credentials): Promise<LoginResponse> => {
    const response = await $fetch(`baseUrl/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(credentials),
    });
    if (response.accessToken && response.refreshToken) {
      accountStore.setTokens(response.accessToken, response.refreshToken);
      setInterceptor();
    }
    return response;
  };

  const logout = () => {
    accountStore.clearTokens();
  };


  setInterceptor();

  return {
    login,
    logout,
  };
};
