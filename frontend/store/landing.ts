import { defineStore } from "pinia";
import { useLandingApi } from "api";

export const useLandingStore = defineStore("landingStore", () => {
  const landingApi = useLandingApi();

  const categories = ref([]);

  const getCategoriesFromAPI = async () => {
    const results = await landingApi.getCategories();
    if (results)
      categories.value.unshift(results);
  };

  return { categories, getCategoriesFromAPI };
});
