export const getRefreshedToken = async () => {
  const { $fetchWithTimeout } = useNuxtApp();
  const refreshToken = getRefreshToken();

  if (!refreshToken) {
    const errorMessage = "No refresh token available";
    throw new Error(errorMessage);
  }

  const { keycloakUrl, clientId } = getKeyCloakDetails();
  const url = `${keycloakUrl}token`;

  const bodyContent = new URLSearchParams({
    grant_type: "refresh_token",
    client_id: clientId,
    refresh_token: refreshToken,
  });

  try {
    const response = await $fetchWithTimeout(url, {
      method: "POST",
      headers: {
        "Content-Type": "application/x-www-form-urlencoded",
      },
      body: bodyContent,
    });

    if (response.access_token) {
      await setUserCookies(response);
      return response.access_token;
    }

    throw new Error("Error Occurred while refreshing token!");
  } catch (error) {
    console.error("Error refreshing token:", error);
    throw error;
  }
};

export const useFetchWithAuth = async (url, options = {}) => {
  const { $fetchWithTimeout } = useNuxtApp();
  let accessToken = getAccessToken();

  const headers = {
    "Content-Type": "application/json",
    Authorization: `Bearer ${accessToken}`,
    // "X-CSRF-Token": csrfToken, // This should come from the store
    ...options.headers,
  };

  let fetchOptions = {
    ...options,
    headers,
  };

  try {
    const response = await $fetchWithTimeout(url, fetchOptions);

    if (response?.error?.value?.statusCode === 401) {
      try {
        // Try refreshing the token
        await getRefreshedToken();
        accessToken = getAccessToken();

        fetchOptions.headers.Authorization = `Bearer ${accessToken}`;
        const newResponse = await $fetchWithTimeout(url, fetchOptions);
        if (newResponse.error?.value) {
          console.log("newResponse.error", newResponse.error);
          let errorMessage = `Request failed with status: ${newResponse.error.value.statusCode}`;
          if (newResponse.error.value.message) {
            errorMessage = newResponse.error.value.message || errorMessage;
          }
        }
        return newResponse;
      } catch (refreshError) {
        console.error("Failed to refresh token:", refreshError);
      }
    } else if (response.error?.value) {
      let errorMessage = `Request failed with status: ${response.error.value.statusCode}`;
      if (response.error.value.message) {
        errorMessage = response.error.value.message || errorMessage;
      }
    }
    return response;
  } catch (error) {
    const errorMessage = `Error Occurred. ${error}`;
    console.log(errorMessage);
  }
};
