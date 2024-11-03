<template>
  <div>
    <div>
      <!-- Main Title -->
      <p class="text-h5 font-bolder q-mt-md q-ml-md q-mb-none">Categories</p>

      <q-layout-grid cols="3" class="q-gutter-md" style="width: 100%">
        <q-card flat class="q-pa-none q-mt-none">
          <!-- Tabs -->
          <q-tabs v-model="tab" dense class="text-grey" align="left">
            <q-tab
              v-for="category in categoriesOptions"
              :key="category.id"
              :name="category.name"
              :label="category.name"
            />
          </q-tabs>

          <q-tab-panels v-model="tab" animated>
            <q-tab-panel
              v-for="category in categoriesOptions"
              :name="category.name"
            >
              <div class="q-pa-md row items-start q-gutter-md">
                <q-card
                  v-for="app in category.mainapplication_set"
                  :key="app.id"
                  flat
                  class="q-pa-none"
                  bordered
                  style="border-radius: 15px; cursor: pointer"
                  @click="openNewTab(app.link)"
                >
                  <img
                    :src="app.image"
                    style="max-height: 300px; object-fit: cover"
                  />
                  <q-card-section>
                    <div class="text-subtitle2 font-bold">
                      {{ app.title }}
                    </div>
                    <div class="text-caption text-grey">
                      {{ app.type }}
                    </div>
                  </q-card-section>
                  <!-- <q-card-actions>
                    <q-btn
                      flat
                      color="primary"
                      label="Visit"
                      @click="openNewTab(app.link)"
                    />
                  </q-card-actions> -->
                </q-card>
              </div>
            </q-tab-panel>
          </q-tab-panels>
        </q-card>
      </q-layout-grid>
    </div>
  </div>
</template>

<script setup>
import { useAppStore } from "@/store/appStore";
import { useLandingStore } from "@/store/landing";
import displayImage from "/assets/images/business.png";
import TechImage from "/assets/images/business.png";
import EconomyImage from "/assets/images/business.png";

const appStore = useAppStore();
const tab = ref("");
const landingStore = useLandingStore();
const showUrlDetails = ref(false);
const loading = ref(false);
const metadata = ref({
  categories: [null],
});

onMounted(async () => {
  await appStore.getCategoryMainApplicationFromAPI();
});

const categoriesOptions = computed(() =>
  appStore.category_main_application.slice(0, 5)
);

watchEffect(() => {
  if (tab.value == "" && appStore.categories.length > 0) {
    tab.value = appStore.categories[0].name;
  }
});

function openNewTab(url) {
  window.open(url, "_blank");
}
</script>

<style scoped></style>
