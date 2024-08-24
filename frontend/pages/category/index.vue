<template>
  <q-page-container style="background-color: #222">
    <q-page>
      <common-container>
        <div class="q-mb-md q-pt-lg text-white">
          <h3 class="text-h3 text-weight-bolder q-mt-none q-mb-sm">
            What is your Goal?
          </h3>
          <h5 class="text-h5 q-my-sm">
            Find the best gamification apps to achieve it!
          </h5>
        </div>
        <div class="flex q-gutter-md">
          <category-card
            v-for="app in categories"
            :key="app.id"
            :app="app"
          /></div></common-container
    ></q-page>
  </q-page-container>
</template>

<script setup>
import { useAppStore } from "@/store/appStore";

const appStore = useAppStore();

onMounted(async () => {
  if (appStore.categories.length == 0) await appStore.getCategoriesFromAPI();
});

const categories = computed(() => appStore.categories);
</script>

<style scoped></style>
