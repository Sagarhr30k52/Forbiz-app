import { defineStore } from "pinia";

export const useMainStore = defineStore("mainStore", () => {
  const openSignupPopup = ref(false);
  const openLoginPopup = ref(false);

  const toggleSignupPopup = () => {
    openSignupPopup.value = !openSignupPopup.value;
  };
  const toggleLoginPopup = () => {
    openLoginPopup.value = !openLoginPopup.value;
  };

  return {
    openSignupPopup,
    toggleSignupPopup,
    openLoginPopup,
    toggleLoginPopup,
  };
});
