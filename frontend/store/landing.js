import {
  getMainApplicationAPI,
  saveMainApplicationAPI,
  getFeaturedAppsAPI,
  getSliderAPI,
} from "@/composables/landing";

export const useLandingStore = defineStore("landingStore", () => {
  const featuredApps = ref([]);
  const slider = ref([]);
  const mainApplications = ref([]);
  saveMainApplicationAPI;
  const getFeaturedAppsFromAPI = async () => {
    const results = await getFeaturedAppsAPI();
    if (results) {
      featuredApps.value = results;
    }
  };

  const getSliderAPIFromAPI = async () => {
    const results = await getSliderAPI();
    if (results) {
      slider.value = results;
    }
  };

  const getMainApplicationFromAPI = async () => {
    const results = await getMainApplicationAPI();
    if (results) {
      mainApplications.value = results;
    }
  };

  const saveMainApplication = async (data) => {
    const result = await saveMainApplicationAPI(data);
    console.log("saved!", result);
    return result;
  };
  

  return {
    slider,
    getSliderAPIFromAPI,
    featuredApps,
    getFeaturedAppsFromAPI,
    mainApplications,
    getMainApplicationFromAPI,
    saveMainApplication,
  };
});
