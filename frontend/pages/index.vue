<template>
  <q-page-container>
    <q-page>
      <landing-hero></landing-hero>
      <landing-app-carousel></landing-app-carousel>
      <landing-app-carousel></landing-app-carousel>
      <landing-app-carousel></landing-app-carousel>
    </q-page>
  </q-page-container>
</template>

<script setup>
// TODO:
// pass everything as props to landing-app-carousel
// Integrate the following API via store:
// /landing/featured-applications/get_detailed_view/
// show the content here

import { useCarouselStore } from '~/store/carouselStore';
const carouselStore = useCarouselStore();

onMounted(() => {
  carouselStore.getCategoriesFromAPI();
});

const carouselData = carouselStore.categories;
</script>

<style lang="scss" scoped></style>
