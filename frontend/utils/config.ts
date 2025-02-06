export const useBaseURL = () => {
  const config = useRuntimeConfig();
  return config.public.NUXT_API_URL;
};

export const useSpecificURL = (appName: string) => {
  return `${useBaseURL()}${appName}/`;
}

export const setUserCookies = (userCookies) => {
  const maxAge = 1800; // userCookies.expires_in + userCookies.refresh_expires_in || 

  const userToken = useCookie("userToken", {
    maxAge,
  });
  userToken.value = { ...userCookies };
};

export const clearCookies = () => {
  const userTokenCookie = useCookie("userToken");
  userTokenCookie.value = null;
};