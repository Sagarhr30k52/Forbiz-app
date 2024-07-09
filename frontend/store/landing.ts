import { defineStore } from "pinia";
import { useLandingApi } from "api";

export const useLandingStore = defineStore("landingStore", () => {
  const landingApi = useLandingApi();

  const categories = ref([]);

  const getCategoriesFromAPI = () => {
    const results = landingApi.getCatgories();
    categories.value.push(value);
  };

  return { categories, getCategoriesFromAPI };
});
