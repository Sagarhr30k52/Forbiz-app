<template>
  <div>
    <!-- Header Navigation -->
    <div class="row q-mb-lg">
      <div class="col">
        <q-tabs
          v-model="tab"
          inline-label
          outside-arrows
          mobile-arrows
          :color="isDark ? 'bg-white text-dark' : 'bg-grey-8 text-white'"
        >
          <q-tab v-for="ta in tabs" :name="ta" :label="ta" />
        </q-tabs>
      </div>
    </div>

    <!-- Trending Cards Grid -->
    <TrendingCards :cards="cards" />

    
    <!-- Main Carousel -->
    <MainCarousel></MainCarousel>

    <!-- Sample Posts using the new dataset -->
    <SamplePosts :posts="samplePosts" @report="onPostReport" @share="onPostShare" />
  </div>
</template>

<script setup>
import { computed, ref } from 'vue';
import { useQuasar } from 'quasar';
import { useAppStore } from '~/store/appStore';
import MainCarousel from '../components/MainCarousel.vue';
import TrendingCards from '~/components/TrendingCards.vue';

const $q = useQuasar();

const isDark = computed(() => $q.dark.isActive);

const tabs = ref(["Trending", "Following"]);
const tab = ref("Trending");

const AppStore = useAppStore();

const onPostReport = (post) => {
  console.log("Reported post:", post);
};

const onPostShare = (post) => {
  console.log("Shared post:", post);
};


const colors = ["yellow-9", "brown-7", "red-9", "purple-8", "teal-9", "blue-8"];
const badgeColors = ["yellow-8", "brown-6", "red-8", "purple-7", "teal-8", "blue-7"];

function pickColor(index) {
  return colors[index % colors.length];
}

function pickBadgeColor(index) {
  return badgeColors[index % badgeColors.length];
}

// Trending cards dataset
const cards = ref([]);
const samplePosts = ref([]);

onMounted(async () => {
  await AppStore.getCategoriesFromAPI();
  cards.value = AppStore.categories.slice(0, 4).map((cat, index) => ({
    title: cat.name,
    color: pickColor(index),
    badgeColor: pickBadgeColor(index),
    textColor: "white",
    image: cat.logo || null,
    slug: cat.slug || cat.name.toLowerCase().replace(/\s+/g, '-'),

  }));
});


// Sample posts dataset
onMounted(async () => {
  await AppStore.getPostsFormAPI();
  samplePosts.value = AppStore.posts.slice(0,8).map(post => ({
    username: post.name || "User",
    avatar: post.logo || "https://via.placeholder.com/32x32/666/white?text=U",
    image: post.logo || null,
    content: post.about || "No content available",
    description : post.sub_name || "No description available",
    timestamp: post.created_at || "Just now",
  }));
}); 
</script>

<style scoped>
.trending-card {
  cursor: pointer;
  transition: transform 0.2s ease;
}

.trending-card:hover {
  transform: translateY(-2px);
}
</style>