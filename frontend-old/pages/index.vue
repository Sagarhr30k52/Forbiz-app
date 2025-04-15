<template>
  <q-page-container>
    <q-page>
      <landing-new-hero></landing-new-hero>
      <landing-category-app></landing-category-app>
      <landing-app-submit></landing-app-submit>
      <!-- <template v-for="data in featuredApps" :key="data.id">
        <landing-app-carousel :featured-data="data"></landing-app-carousel>
      </template> -->
    </q-page>
  </q-page-container>
</template>

<script setup>
// import { useLandingStore } from "@/store/landing";

// const landingStore = useLandingStore();

// onMounted(async () => {
//   if (landingStore.featuredApps?.length == 0)
//     await landingStore.getFeaturedAppsFromAPI();
// });

// const featuredApps = computed(() => landingStore.featuredApps);
</script>

<style lang="scss" scoped></style>
