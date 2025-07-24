const appName = "application";

export const getCategoriesAPI = async () => {
  const results = await $fetch(`${useSpecificURL(appName)}Post-category/`);
  return results;
};

export const getPostTypeAPI = async () => {
  const results = await $fetch(`${useSpecificURL(appName)}Post-type/`);
  return results;
};


export const getCategoryMainApplicationAPI = async () => {
  const results = await $fetch(`
    ${useSpecificURL(appName)}category/main_application_details/
  `);
  return results;
};

export const getAppsAPI = async (filters) => {
  return await $fetch(`
    ${useSpecificURL(appName)}application-details/?${filters}
  `);
};

export const getAppDetailAPI = async (id) => {
  return await $fetch(`${useSpecificURL(appName)}application-details/${id}/`);
};

export const getStoreAPI = async (category, type, search) => {
  return await $fetch(`${useSpecificURL(appName)}store/`);
};

export const getSimilarAppAPI = async () => {
  return await $fetch(`${useSpecificURL(appName)}similar-application/`);
};