import { defineStore } from "pinia";
import StepperPopup from "~/components/StepperPopup.vue";

export const useMainStore = defineStore("mainStore", () => {
  const openSignupPopup = ref(false);
  const openLoginPopup = ref(false);
  const openSteperPopup = ref(false);

  const toggleSignupPopup = () => {
    openSignupPopup.value = !openSignupPopup.value;
  };
  const toggleLoginPopup = () => {
    openLoginPopup.value = !openLoginPopup.value;
  };
  const toggleSteperPopup = () => {
    openSteperPopup.value = !openSteperPopup.value;
  };
  return {
    openSignupPopup,
    toggleSignupPopup,
    openLoginPopup,
    toggleLoginPopup,
    openSteperPopup,
    toggleSteperPopup,
  };
});
