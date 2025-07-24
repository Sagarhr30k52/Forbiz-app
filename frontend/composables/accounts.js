import { setUserCookies, clearUserCookies } from "@/utils/config";
import { useAccountStore } from "@/store/accounts";

const appName = "accounts";

export const login = async (credentials) => {
  const response = await $fetch(`${useSpecificURL(appName)}login/`, {
    method: "POST",
    body: JSON.stringify(credentials),
  });


  if (response?.tokens?.access) {
    // Store tokens in cookies
    setUserCookies(response.tokens);

    // Store tokens in Pinia state
    const accountStore = useAccountStore();
    accountStore.setTokens(response.tokens.access, response.tokens.refresh);
  }

  return {};
};


export const registerUser = async (userData) => {
  return await $fetch(`${useSpecificURL(appName)}signup/`, {
    method: "POST",
    body: userData,
  });
};


export const logout = async () => {
  const response = await $fetch(`${useSpecificURL(appName)}logout/`, {
    method: "POST",
  });

  // Clear cookies
  clearUserCookies();

  // Reset store
  const accountStore = useAccountStore();
  accountStore.resetStore();

  return response;
};