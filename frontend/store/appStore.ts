export const useAppStore = defineStore("appStore", () => {
  const categories = ref([]);
  const category_main_application = ref([]);
  const apps = ref([]);
  const appDetail = ref([]);
  const store = ref([]);
  const similarApp = ref([]);

  const getCategoriesFromAPI = async () => {
    const results = await getCategoriesAPI();
    console.log({ results });
    if (results) {
      categories.value = results;
    }
  };

  const getCategoryMainApplicationFromAPI = async () => {
    const results = await getCategoryMainApplicationAPI();
    console.log({ results });
    if (results) {
      category_main_application.value = results;
    }
  };

  const getAppsFromAPI = async (filters: string) => {
    const results = await getAppsAPI(filters);
    if (results) {
      apps.value = results;
    }
  };

  const getAppDetailFromAPI = async (id: number) => {
    const results = await getAppDetailAPI(id);
    if (results) {
      appDetail.value = results;
    }
  };

  const getStoreFromAPI = async () => {
    const results = await getStoreAPI();
    if (results) {
      store.value = results;
    }
  };

  const getSimilarAppFromAPI = async () => {
    const results = await getSimilarAppAPI();
    if (results) {
      similarApp.value = results;
    }
  };

  return {
    categories,
    getCategoriesFromAPI,
    apps,
    getAppsFromAPI,
    appDetail,
    getAppDetailFromAPI,
    store,
    getStoreFromAPI,
    similarApp,
    getSimilarAppFromAPI,
    getCategoryMainApplicationFromAPI,
    category_main_application,
  };
});
