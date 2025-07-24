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
    <div class="row q-col-gutter-md q-mb-lg">
      <div 
        v-for="(card, index) in trendingCards" 
        :key="index" 
        class="col-xs-12 col-sm-6"
      >
        <q-card
          :class="`bg-${card.color} text-white trending-card`"
          style="
            height: 120px;
            border-radius: 12px;
            position: relative;
            overflow: hidden;
          "
        >
          <div v-if="card.image" class="absolute-top-right q-pa-sm">
            <q-img
              :src="card.image"
              style="width: 60px; height: 40px; border-radius: 4px"
            />
          </div>
          <q-card-section class="absolute-bottom q-pa-md">
            <div class="row items-center">
              <div
                :class="`bg-${card.badgeColor} rounded-borders q-pa-xs q-mr-sm`"
                style="
                  width: 24px;
                  height: 24px;
                  display: flex;
                  align-items: center;
                  justify-content: center;
                "
              >
                <span
                  :class="`text-${card.textColor} text-weight-bold`"
                  style="font-size: 12px"
                >
                  {{ index + 1 }}
                </span>
              </div>
              <span class="text-weight-medium">{{ card.title }}</span>
            </div>
          </q-card-section>
        </q-card>
      </div>
    </div>
    
    <!-- Main Carousel -->
    <MainCarousel></MainCarousel>

    <!-- Sample Posts using the new dataset -->
    <div v-for="(post, index) in samplePosts" :key="index" class="q-mb-md">
      <q-card
        :class="isDark ? 'bg-grey-8 text-white' : 'bg-white text-grey-8'"
        style="border-radius: 12px"
      >
        <q-card-section class="q-pa-md">
          <div class="row items-center q-mb-md">
            <q-avatar size="32px" class="q-mr-sm">
              <img :src="post.avatar" />
            </q-avatar>
            <div class="col">
              <div class="text-weight-medium">{{ post.username }}</div>
            </div>
            <q-btn
              flat
              dense
              round
              icon="more_horiz"
              :color="isDark ? 'grey-5' : 'grey-6'"
              size="sm"
            />
          </div>

          <div v-if="post.image" class="q-mb-md">
            <!-- <q-img
              :src="post.image"
              style="border-radius: 8px; max-height: 300px"
              fit="cover"
            /> -->
          </div>

          <div :class="isDark ? 'text-grey-3' : 'text-grey-7'">
            {{ post.content }}
          </div>
        </q-card-section>
      </q-card>
    </div>
  </div>
</template>

<script setup>
import { computed, ref } from 'vue';
import { useQuasar } from 'quasar';
import { useAppStore } from '~/store/appStore';
import MainCarousel from '../components/MainCarousel.vue';

const $q = useQuasar();

const isDark = computed(() => $q.dark.isActive);

const tabs = ref(["Trending", "Following"]);
const tab = ref("Trending");

const AppStore = useAppStore();


const colors = ["yellow-9", "brown-7", "red-9", "purple-8", "teal-9", "blue-8"];
const badgeColors = ["yellow-8", "brown-6", "red-8", "purple-7", "teal-8", "blue-7"];

function pickColor(index) {
  return colors[index % colors.length];
}

function pickBadgeColor(index) {
  return badgeColors[index % badgeColors.length];
}

// Sample posts dataset
const samplePosts = ref([
  {
    username: "sagar",
    avatar: "https://via.placeholder.com/32x32/666/white?text=V",
    image: "https://via.placeholder.com/500x300/333/666",
    content: "Check out my latest artwork! What do you think about this style?"
  },
  {
    username: "kapil",
    avatar: "https://via.placeholder.com/32x32/4CAF50/white?text=T",
    image: "https://via.placeholder.com/500x300/4CAF50/white",
    content: "Just visited this amazing place! The views were breathtaking."
  },
  {
    username: "Dev",
    avatar: "https://via.placeholder.com/32x32/FF9800/white?text=F",
    image: "https://via.placeholder.com/500x300/FF9800/white",
    content: "Made this delicious recipe today - it turned out perfect!"
  },
  {
    username: "shubham",
    avatar: "https://via.placeholder.com/32x32/2196F3/white?text=G",
    content: "Just read about the new tech developments. The future is exciting!"
  },
  {
    username: "Raja",
    avatar: "https://via.placeholder.com/32x32/9C27B0/white?text=B",
    image: "https://via.placeholder.com/500x300/9C27B0/white",
    content: "Finished this book in one sitting. Highly recommend to all readers!"
  }
]);


// Trending cards dataset
const trendingCards = ref([]);

onMounted(async () => {
  await AppStore.getCategoriesFromAPI();

  trendingCards.value = AppStore.categories.slice(0, 4).map((cat, index) => ({
    title: cat.name,
    color: pickColor(index),
    badgeColor: pickBadgeColor(index),
    textColor: "white",
    image: cat.logo || null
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