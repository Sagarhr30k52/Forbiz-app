const baseUrl = "http://localhost:8000/";
export const useLandingApi = () => {
  return {
    getCategories: async () => {
      return await $fetch(`${baseUrl}application/category/`, {
        method: "GET",
        headers: { "Content-Type": "application/json" },
      });
    },
  };
};

export const useRegisterUser = () => {
  return {
    registerUser: async (userData) => {
      return await $fetch(`${baseUrl}accounts/signup/`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: userData,
      });
    },
  };
};
