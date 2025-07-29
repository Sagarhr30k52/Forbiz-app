import { useSpecificURL } from "@/utils/useApiConfig";

const appName = "landing";

export const getSliderAPI = async () => {
  return await $fetch(`${useSpecificURL(appName)}slider/`);
};

export const getFeaturedAppsAPI = async () => {
  return await $fetch(
    `${useSpecificURL(appName)}featured-applications/get_detailed_view/`
  );
};

export const getMainApplicationAPI = async () => {
  const results = await $fetch(`${useSpecificURL(appName)}main-applications/`);
  return results;
};

export const saveMainApplicationAPI = async (data) => {
  const results = await $fetch(`${useSpecificURL(appName)}main-applications/`, {
    method: "POST",
    headers: {
      Accept: "application/json",
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data), // Convert the body to JSON
  });
  return results;
};
