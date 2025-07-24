<template>
  <div>
    <SamplePosts :posts="samplePosts" @report="onPostReport" @share="onPostShare" />
  </div>
</template>

<script setup>
import { useRoute } from 'vue-router';
import SamplePosts from '~/components/SamplePosts.vue';
import { useAppStore } from '~/store/appStore';

const route = useRoute();
const slug = route.params.slug;

const AppStore = useAppStore();
const samplePosts = ref([]);

const onPostReport = (post) => {
  console.log("Reported post:", post);
};
const onPostShare = (post) => {
  console.log("Shared post:", post);
};


onMounted(async () => {
  await AppStore.getPostsByCategoryFromAPI(slug);
  samplePosts.value = AppStore.postsByCategory.map(post => ({
    username: post.name || "User",
    avatar: post.logo || "https://via.placeholder.com/32x32/666/white?text=U",
    image: post.logo || null,
    content: post.about || "No content available",
    description : post.sub_name || "No description available",
    timestamp: post.created_at || "Just now",
  }));
}); 



</script>


<style>

</style>