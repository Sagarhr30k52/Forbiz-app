import { useFetchCategories } from '~/api/carousel'; 

export const useCategoryStore = defineStore('categoryStore', () => {
  const categories = ref<any>([]);
  const error = ref<string | null>(null);
  const category=useFetchCategories()
  const getCategoriesFromAPI = async () => {
    error.value = null;
    try {
      const data = await category.fetchCategories();
      categories.value = data;
    } catch (err) {
      error.value = (err as Error).message;
    }
  };

  return { categories,error, getCategoriesFromAPI };
});
if (import.meta.hot) {
    import.meta.hot.accept(acceptHMRUpdate(useCategoryStore, import.meta.hot));
  }
  