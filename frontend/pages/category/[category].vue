<template>
  <q-page-container style="background-color: #222">
    <q-page>
      <common-container>
        <div class="q-mt-md">
          <div v-if="loading">Loading...</div>
          <div v-else>
            <common-filter-dialog />
            <div class="q-mb-md q-pt-lg text-white">
              <h4 class="text-h4 text-weight-bolder q-mt-none q-mb-sm">
                {{ appData.length }} apps for
                <span
                  style="
                    margin-left: 10px;
                    font-size: 2.25rem;
                    font-weight: 900;
                    color: #ffb86b;
                  "
                >
                  {{ category?.name }}
                </span>
              </h4>
              <h6 class="text-h6 q-my-sm">
                {{ category?.description }}
              </h6>
            </div>

            <div class="flex q-gutter-md">
              <app-list-card
                v-for="app in appData"
                :key="app.id"
                :app="app"
                @click="appClicked(app.id)"
                class="list-card"
              />
            </div>
          </div>
        </div> </common-container
    ></q-page>
  </q-page-container>
</template>

<script setup>
import { useAppStore } from "@/store/appStore";

const appStore = useAppStore();
const route = useRoute();

const categoryId = route.params.category;
const filters = ref({});
const loading = ref(false);

onMounted(async () => {
  loading.value = true;
  if (categoryId) {
    filters.value.category = categoryId;
  }
  await getApps();
  loading.value = false;
});

const convertFiltersToString = () => {
  return Object.keys(filters.value)
    .map((key) => `${key}=${filters.value[key]}`)
    .join("&");
};

const getApps = async () => {
  const filterString = convertFiltersToString();
  await appStore.getAppsFromAPI(filterString);
};

const appData = computed(() => appStore.apps);

const category = computed(() =>
  appStore.categories.find((x) => x.id == categoryId)
);

const appClicked = (id) => {
  navigateTo(`/app/${id}`);
};
</script>
<style scoped>
.list-card :hover {
  cursor: pointer;
}
</style>
