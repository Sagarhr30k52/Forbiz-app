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
                  v-for="app in category.mainapplications"
                  :key="app.id"
                  flat
                  class="q-pa-none full-height"
                  bordered
                  style="
                    border-radius: 15px;
                    cursor: pointer;
                    max-width: 640px;
                    height: 100%;
                  "
                  @click="openNewTab(app)"
                >
                  <img
                    :src="
                      app.image ||
                      app.json_data.image ||
                      app.json_data.imageSecureUrl
                    "
                    class="q-mx-auto"
                    style="height: 300px; object-fit: cover; width: auto"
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

    <q-dialog v-model="showUrlDetails">
      <q-card style="width: 1000px; max-width: 80vw" class="border-radius">
        <q-card-section class="row items-center q-pb-none">
          <div class="text-h6">Details</div>
          <q-space />
          <q-btn icon="close" flat round dense v-close-popup />
        </q-card-section>

        <q-card-section>
          <template v-if="selectedApp.link.includes('instagram')">
            Sorry, can't preview here
          </template>
          <iframe
            v-else-if="selectedApp.link.includes('youtube')"
            width="100%"
            height="515"
            :src="selectedApp.json_data.video"
            title="YouTube video player"
            frameborder="0"
            allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
            referrerpolicy="strict-origin-when-cross-origin"
            allowfullscreen
          ></iframe>

          <iframe
            v-else
            :src="selectedApp.link"
            width="100%"
            height="500px"
            style="border: none"
          ></iframe>
        </q-card-section>
      </q-card>
    </q-dialog>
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
const selectedApp = ref("");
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
  showUrlDetails.value = true;
  selectedApp.value = url;
}
</script>

<style scoped></style>
