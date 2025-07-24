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

export const getPostsAPI = async () => {
  return await $fetch(`
    ${useSpecificURL(appName)}post/
  `);
};

export const getPostsByCategoryAPI = async (slug) => {
  console.log(`
    ${useSpecificURL(appName)}post/?category=${slug}
  `);
  return await $fetch(`
    ${useSpecificURL(appName)}post/?category=${slug}
  `);
  
}