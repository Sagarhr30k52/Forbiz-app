
const appName = "account";
export const login = async (credentials) => {
  const response = await $fetch(`${useSpecificURL(appName)}login/`, {
    method: "POST",
    body: JSON.stringify(credentials),
  });
  // console.log(response,"response")
  // if (response && response?.tokens &&  response?.tokens?.access) {
  //   accountStore.setTokens(response?.tokens?.access, response?.tokens?.refresh);
  // }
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
