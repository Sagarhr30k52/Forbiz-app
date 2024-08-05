export const useLandingApi = () => {
  const baseUrl = "http://localhost:8000/";
  return {
    getCategories: async () => {
      return await $fetch(`${baseUrl}application/category/`, {
        method: "GET",
        headers: { "Content-Type": "application/json" },
      });
    },
  };
};
