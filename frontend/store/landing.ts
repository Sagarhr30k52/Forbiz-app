import { useLandingApi } from "~/api/landing";

export const useLandingStore = defineStore("landingStore", () => {
  const landingApi = useLandingApi();
  const categories = ref([]);

  const getCategoriesFromAPI = async () => {
    const data = await landingApi.getCategories();
    if (data) {
      categories.value = data;
    }
  };

  return { categories, getCategoriesFromAPI };
});

if (import.meta.hot) {
  import.meta.hot.accept(acceptHMRUpdate(useLandingStore, import.meta.hot));
}
