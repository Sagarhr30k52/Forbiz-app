<template>
  <div v-if="categoryCardData.length > 0">
    <category-cards :cards="categoryCardData" is-industry-page />
  </div>
  <div v-else class="q-mb-lg">
    <p class="text-center">No categories available at the moment.</p>
  </div>
  <div v-if="categoryCardData.length > 0 && PostsListData.length > 0" class="q-mt-lg">
  <post-list :posts="PostsListData" @report="onPostReport" @share="onPostShare" />
</div>

<!-- Handle the case where categories exist but posts don't -->
<div v-else-if="categoryCardData.length > 0" class="q-mt-lg">
  <p class="text-center">No posts available at the moment.</p>
</div>
</template>

<script setup>
import { useAppStore } from "~/store/appStore";

const AppStore = useAppStore();

const colors = ["yellow-9", "brown-7", "red-9", "purple-8", "teal-9", "blue-8"];
const badgeColors = ["yellow-8", "brown-6", "red-8", "purple-7", "teal-8", "blue-7",];

function pickColor(index) {
  return colors[index % colors.length];
}
function pickBadgeColor(index) {
  return badgeColors[index % badgeColors.length];
}

const categoryCardData = ref([]);
const PostsListData = ref([]);
const getCategory = async () => {
  await AppStore.getCategoriesFromAPI();
  categoryCardData.value = AppStore.categories.map((category, index) => ({
    title: category.name,
    color: pickColor(index),
    badgeColor: pickBadgeColor(index),
    textColor: "white",
    image: category.logo,
    slug: category.slug || category.name
  .toLowerCase()
  .replace(/[^a-z0-9]+/g, "-")
  .replace(/^-+|-+$/g, ""),
  }));
};

const getPosts = (async () => {
  await AppStore.getPostsFormAPI();
  PostsListData.value = AppStore.posts.map(post => ({
    username: post.name,
    avatar: post.logo,
    image: post.logo,
    content: post.about,
    description : post.sub_name,
    timestamp: post.created_at,
  }));
});
onMounted(() => {
  getCategory();
  getPosts();
});
</script>

<style scoped></style>
