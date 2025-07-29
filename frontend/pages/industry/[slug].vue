<template>
  <div v-if="postListData.length > 0" class="q-gutter-md">
    <post-list :posts="postListData" @report="onPostReport" @share="onPostShare" />
  </div>
  <div v-else class="q-gutter-md">
    <p class="text-center">No posts available for this category.</p>
  </div>
</template>

<script setup>
import { useRoute } from "vue-router";
import { useAppStore } from "~/store/appStore";

const route = useRoute();
const slug = route.params.slug;

const AppStore = useAppStore();
const postListData = ref([]);

const onPostReport = (post) => {
  console.log("Reported post:", post);
};
const onPostShare = (post) => {
  console.log("Shared post:", post);
};

const getPostBySlug = async () => {
  await AppStore.getPostsByCategoryFromAPI(slug);
  postListData.value = AppStore.postsByCategory.map((post) => ({
    username: post.name,
    avatar: post.logo,
    image: post.logo,
    content: post.about,
    description: post.sub_name,
    timestamp: post.created_at,
  }));
};

onMounted(() => {
  getPostBySlug();
});
</script>

<style></style>
