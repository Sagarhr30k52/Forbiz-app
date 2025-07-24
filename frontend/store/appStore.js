export const useAppStore = defineStore("appStore", () => {
  const categories = ref([]);
  const category_main_application = ref([]);
  const apps = ref([]);
  const appDetail = ref([]);
  const store = ref([]);
  const similarApp = ref([]);
  const postTypes = ref([]);

  const getCategoriesFromAPI = async () => {
    const results = await getCategoriesAPI();
    if (results) {
      categories.value = results;
    }
  };

  const getPostTypeFromAPI = async () => {
    const results = await getPostTypeAPI();
    if(results) {
      postTypes.value = results;
    }
  };

  const getCategoryMainApplicationFromAPI = async () => {
    const results = await getCategoryMainApplicationAPI();
    if (results) {
      category_main_application.value = results;
    }
  };

  const getAppsFromAPI = async (filters) => {
    const results = await getAppsAPI(filters);
    if (results) {
      apps.value = results;
    }
  };

  const resetStore = () => {
  categories.value = [];
  apps.value = [];
  appDetail.value = [];
  store.value = [];
  similarApp.value = [];
  category_main_application.value = [];
  };


  return {
    categories,
    getCategoriesFromAPI,
    apps,
    getAppsFromAPI,
    appDetail,
    getCategoryMainApplicationFromAPI,
    category_main_application,
    resetStore,
    postTypes,
    getPostTypeFromAPI,
  };
});