import { useRegisterUser } from "~/api/landing";
import { defineStore } from 'pinia';

export const useRegistrationStore = defineStore("registrationStore", () => {
  const registrationApi = useRegisterUser();
  const submitRegistrationForm = async (data) => {
    const response = await registrationApi.registerUser(data);
    if (response) {
      return response;
    }
  };

  return { submitRegistrationForm };
});

if (import.meta.hot) {
  import.meta.hot.accept(acceptHMRUpdate(useRegistrationStore, import.meta.hot));
}
