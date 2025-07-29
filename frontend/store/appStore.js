import { defineStore } from "pinia";
import { ref } from "vue";

export const useAppStore = defineStore("appStore", () => {
  const categories = ref([]);
  const posts = ref([]);
  const postTypes = ref([]);
  const postsByCategory = ref([]);

  // get categories
  const getCategoriesFromAPI = async () => {
    const results = await getCategoriesAPI();
    if (results) {
      categories.value = results;
    }
  };

  // get post types
  const getPostTypeFromAPI = async () => {
    const results = await getPostTypeAPI();
    if(results) {
      postTypes.value = results;
    }
  };

  // get posts
  const getPostsFormAPI = async () => {
    const results = await getPostsAPI();
    if (results) {
      posts.value = results;
    }
  };

  const getPostsByCategoryFromAPI = async (slug) => {
    const results = await getPostsByCategoryAPI(slug);
    if (results) {
      postsByCategory.value = results;
    }

  }

  // const resetStore = () => {
  // categories.value = [];
  // posts.value = [];
  // postTypes.value = [];
  // };

  return {
    categories,
    getCategoriesFromAPI,
    postTypes,
    getPostTypeFromAPI,
    posts,
    getPostsFormAPI,
    postsByCategory,
    getPostsByCategoryFromAPI,
  };
});
