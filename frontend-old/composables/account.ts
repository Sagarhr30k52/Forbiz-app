const appName = "accounts";
import { setUserCookies } from "@/utils/config";
import { useAccountStore } from "@/store/accounts";

export const login = async (credentials) => {
  const response = await $fetch(`${useSpecificURL(appName)}login/`, {
    method: "POST",
    body: JSON.stringify(credentials),
  });

  console.log(response, "response");

  if (response?.tokens?.access) {
    // Store tokens in cookies
    setUserCookies(response.tokens);

    // Store tokens in Pinia state
    const accountStore = useAccountStore();
    accountStore.setTokens(response.tokens.access, response.tokens.refresh);
  }

  return response;
};

export const useRegisterUser = async (userData) => {
  return await $fetch(`${useSpecificURL(appName)}signup/`, {
    method: "POST",
    body: userData,
  });
};

// TODO: Fix this
export const logout = async () => {
  return await $fetch(`${useSpecificURL(appName)}logout/`, {
    method: "POST",
  });
};
