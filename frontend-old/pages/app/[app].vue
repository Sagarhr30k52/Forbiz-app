<template>
  <q-page-container>
    <q-page style="background-color: #222">
      <common-container>
        <div class="q-pt-md">
          <app-card :data="appData"></app-card></div></common-container
    ></q-page>
  </q-page-container>
</template>

<script setup>
import { useAppStore } from "@/store/appStore";

const route = useRoute();
const appId = route.params.app;
const appStore = useAppStore();
const loading = ref(false);

onMounted(async () => {
  loading.value = true;
  if (appId) await getAppDetail();
  loading.value = false;
});

const getAppDetail = async () => {
  await appStore.getAppDetailFromAPI(appId);
};

const appData = computed(() => appStore.appDetail);
</script>
