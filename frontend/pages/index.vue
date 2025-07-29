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
    <div v-if="CategoryCardsData.length > 0">
      <category-cards :cards="CategoryCardsData" />
    </div>
    <div v-else class="q-mb-lg">
      <p class="text-center">No category cards available at the moment.</p>
    </div>

    <!-- Main Carousel -->
    <home-carousel />

    <!-- PostList Section (Only show if categories exist) -->
    <div
      v-if="CategoryCardsData.length > 0 && PostsListData.length > 0"
      class="q-mt-lg"
    >
      <post-list
        :posts="PostsListData"
        @report="onPostReport"
        @share="onPostShare"
      />
    </div>

    <div v-else-if="CategoryCardsData.length > 0" class="q-mt-lg">
      <p class="text-center">No posts available at the moment.</p>
    </div>
  </div>
</template>

<script setup>
import { computed, ref } from "vue";
import { useQuasar } from "quasar";
import { useAppStore } from "~/store/appStore";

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
const badgeColors = [
  "yellow-8",
  "brown-6",
  "red-8",
  "purple-7",
  "teal-8",
  "blue-7",
];

function pickColor(index) {
  return colors[index % colors.length];
}

function pickBadgeColor(index) {
  return badgeColors[index % badgeColors.length];
}

// Trending cards dataset
const CategoryCardsData = ref([]);
const PostsListData = ref([]);

const getCategory = async () => {
  await AppStore.getCategoriesFromAPI();
  CategoryCardsData.value = AppStore.categories
    .slice(0, 4)
    .map((cat, index) => ({
      title: cat.name,
      color: pickColor(index),
      badgeColor: pickBadgeColor(index),
      textColor: "white",
      image: cat.logo,
      slug: cat.slug || cat.name.toLowerCase().replace(/\s+/g, "-"),
    }));
};

const getPosts = async () => {
  await AppStore.getPostsFormAPI();
  PostsListData.value = AppStore.posts.slice(0, 8).map((post) => ({
    username: post.name,
    avatar: post.logo,
    image: post.logo,
    content: post.about,
    description: post.sub_name,
    timestamp: post.created_at,
  }));
};

onMounted(() => {
  getCategory();
  getPosts();
});

// Sample posts dataset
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
