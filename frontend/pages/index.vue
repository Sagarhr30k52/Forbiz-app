<template>
  <q-page-container>
    <q-page>
      <landing-hero></landing-hero>
      <landing-product-carousel></landing-product-carousel>
      <landing-product-carousel></landing-product-carousel>
      <landing-product-carousel></landing-product-carousel>
    </q-page>
  </q-page-container>
</template>

<script setup>
import { useMainStore } from "~/store/main";

const mainStore = useMainStore();

const newVar = ref("");

onMounted(async() => {
  await getCategoriesFromAPI()
})

console.log(
  "to access newVar data in script => ",
  newVar.value,
  mainStore.egList
);
</script>

<style lang="scss" scoped></style>
