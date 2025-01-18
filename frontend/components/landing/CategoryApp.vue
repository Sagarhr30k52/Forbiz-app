<template>
  <div class="row q-mt-xl">
    <div class="col-0 col-md-1"></div>
    <div class="col-12 col-md-10">
      <!-- Main Title -->
      <div class="text-h5" style="font-weight: 600">Categories</div>

      <q-layout-grid cols="3" class="q-gutter-md" style="width: 100%">
        <q-card flat class="q-pa-none q-mt-none">
          <!-- Tabs -->
          <q-tabs v-model="tab" dense active-bg-color="grey-13" align="left">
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
                  <template
                    v-if="
                      ['t.co', 'twitter.com', 'x.com'].some((keyword) =>
                        app.link.includes(keyword)
                      )
                    "
                  >
                    <common-twitter-embed
                      :tweet-url="app.link"
                    ></common-twitter-embed>
                  </template>
                  <template v-else>
                    <img
                      :src="
                        app.image ||
                        app.json_data.image ||
                        app.json_data.imageSecureUrl
                      "
                      class="q-mx-auto bnw-image"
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
                  </template>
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
import { useAppStore } from "@/store/appStore";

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
  if (tab.value == "" && appStore.categories.length > 0) {
    tab.value = appStore.categories[0].name;
  }
});

function openNewTab(url) {
  if (
    ["instagram", "fb", "meta"].some((keyword) => url.link.includes(keyword))
  ) {
    window.open(url.link, "_blank");
  } else {
    showUrlDetails.value = true;
    selectedApp.value = url;
  }
}
</script>

<style scoped>
.bnw-image {
  filter: grayscale(100%);
  transition: filter 0.3s ease;
}

.bnw-image:hover {
  filter: grayscale(0%);
}
</style>
