<template>
  <div class="row q-mt-xl">
    <div class="col-0 col-md-1"></div>
    <div class="col-12 col-md-10">
      <!-- Main Title -->
      <div class="text-h5 text-left category-hover">Industries</div>

      <q-card flat class="q-pa-none q-mt-none">
        <!-- Tabs -->
        <q-tabs
          v-model="tab"
          dense
          active-bg-color="transparent"
          align="left"
          class="custom-tabs"
        >
          <q-tab
            v-for="category in categoriesOptions"
            :key="category.id"
            :name="category.name"
            :label="category.name"
            class="custom-tab"
          />
        </q-tabs>

        <!-- Panels -->
        <q-tab-panels v-model="tab" animated class="q-pa-none">
          <q-tab-panel
            v-for="category in categoriesOptions"
            :key="category.id"
            :name="category.name"
            class="category-tab-panel"
          >
            <div class="card-container">
              <q-card
                v-for="app in category.mainapplications"
                :key="app.id"
                flat
                bordered
                class="card-item"
                :style="getCardStyle(app)"
                @click="openNewTab(app)"
              >
                <div class="image-wrapper">
                  <img
                    :src="
                      app.image ||
                      app.json_data.image ||
                      app.json_data.imageSecureUrl
                    "
                    class="bnw-image"
                    :style="getImageStyle(app)"
                  />
                  <div class="category-label-overlay">
                    {{ app.title }}
                  </div>
                </div>
                <q-card-section class="card-content" style="background-color: lightgray;">
                  <div class="text-h6 font-bold text-truncate">
                    {{ app.title }}
                  </div>
                  <div class="text-caption text-grey text-truncate">
                    {{ app.type }}
                  </div>
                  <div class="text-caption text-grey text-truncate">
                    {{ app.lorem }}
                  </div>
                </q-card-section>
              </q-card>
            </div>
          </q-tab-panel>
        </q-tab-panels>
      </q-card>
    </div>

    <q-dialog v-model="showUrlDetails">
      <q-card style="width: 1000px; max-width: 80vw" class="border-radius">
        <q-card-section class="row items-center q-pb-none">
          <div class="text-h6 text-left">Details</div>
          <q-space />
          <q-btn icon="close" flat round dense v-close-popup />
        </q-card-section>

        <q-card-section>
          <template v-if="selectedApp.link in ['instagram', 'fb', 'meta']">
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
import { ref, computed, onMounted, watchEffect } from "vue";
import { useAppStore } from "@/store/appStore";
import "@/assets/style/custom-styles.css";

const appStore = useAppStore();
const tab = ref("");
const showUrlDetails = ref(false);
const selectedApp = ref("");

onMounted(async () => {
  await appStore.getCategoryMainApplicationFromAPI();
});

const categoriesOptions = computed(() =>
  appStore.category_main_application.slice(0, 5)
);

watchEffect(() => {
  if (tab.value === "" && appStore.categories.length > 0) {
    tab.value = appStore.categories[0].name;
  }
});

function openNewTab(app) {
  showUrlDetails.value = true;
  selectedApp.value = app;
}

const getCardStyle = (app) => {
  const aspectRatio = app.json_data.aspectRatio || 1;
  const width = aspectRatio > 1 ? "70%" : "50%";
  return `
    width: ${width};
    height: auto;
    border-radius: 15px;
    cursor: pointer;
    display: flex;
    flex-direction: row;
    margin: 10px;
    
  `;
};

const getImageStyle = (app) => {
  return `
    width: 100%;
    height: auto;
    object-fit: contain;
  `;
};
</script>

<style scoped>
.card-container {
  display: flex;
  flex-wrap: wrap;
  gap: 16px;
  padding: 10px;
}

.card-item {
  overflow: hidden;
  transition: transform 0.2s ease-in-out, box-shadow 0.2s ease-in-out;
}

.card-item:hover {
  transform: translateY(-5px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.bnw-image {
  filter: grayscale(100%);
  transition: filter 0.3s ease;
}

.bnw-image:hover {
  filter: grayscale(0%);
}

.category-label-overlay {
  position: absolute;
  bottom: 10px;
  left: 10px;
  background: rgba(0, 0, 0, 0.7);
  color: white;
  padding: 5px 10px;
  border-radius: 5px;
  font-size: 12px;
  font-weight: bold;
}

.text-truncate {
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
</style>
