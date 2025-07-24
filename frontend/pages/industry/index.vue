<template>
  <TrendingCards :cards="trendingCards" is-industry-page></TrendingCards>
</template>

<script setup>
import { ref } from "vue";
import { useAppStore } from "~/store/appStore";
const AppStore = useAppStore();

const colors = ["yellow-9", "brown-7", "red-9", "purple-8", "teal-9", "blue-8"];
const badgeColors = ["yellow-8", "brown-6", "red-8", "purple-7", "teal-8", "blue-7"];

function pickColor(index) {
  return colors[index % colors.length];
}
function pickBadgeColor(index) {
  return badgeColors[index % badgeColors.length];
}

const trendingCards = ref([]);
onMounted(async () => {
  await AppStore.getCategoriesFromAPI();
  trendingCards.value = AppStore.categories.map((category, index) => ({
    title: category.name,
    color: pickColor(index),
    badgeColor: pickBadgeColor(index),
    textColor: "white",
    image: category.logo || null,
    slug: category.slug || category.name.toLowerCase().replace(/\s+/g, '-'),
  }));
});


</script>

<style scoped></style>
