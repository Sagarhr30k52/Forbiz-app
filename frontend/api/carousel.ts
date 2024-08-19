const baseUrl = "http://localhost:8000/";

export const useFetchCategories = () => {
  const categories = ref<any>([]);
  const error = ref<any>(null);
  const fetchCategories = async () => {
    try {
      const { data,error} = await useFetch(`${baseUrl}application/category/`, {
        method: 'GET',
        headers: { 'Content-Type': 'application/json' },
      });

      if (data) {
        categories.value = data.value as [];
      } 
    } catch (err) {
      error.value = err as Error;
    } 
  };

  return {
    categories,
    error,
    fetchCategories,
  };
};
