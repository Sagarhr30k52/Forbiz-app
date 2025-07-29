import { defineStore } from "pinia";
import { ref } from "vue";

export const useLandingStore = defineStore("landingStore", () => {
  const featuredApps = ref([]);
  const slider = ref([]);
  const mainApplications = ref([]);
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


  return {
    slider,
    getSliderAPIFromAPI,
    featuredApps,
    getFeaturedAppsFromAPI,
    mainApplications,
  };
});
