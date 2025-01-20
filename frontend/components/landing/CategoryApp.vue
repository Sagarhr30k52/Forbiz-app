<template>
  <div class="row q-mt-xl">
    <div class="col-0 col-md-1"></div>
    <div class="col-12 col-md-10">
      <!-- Main Title -->
      <div class="text-h5 text-left category-hover" >Categories</div>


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
            :name="category.name"
            class="category-tab-panel"
          >
            <div
              class="row items-start q-gutter-md justify-start"
              style="text-align: left; flex-wrap: wrap;"
            >
              <q-card
                v-for="app in category.mainapplications"
                :key="app.id"
                flat
                bordered
                class="card-left-align"
                style="
                  border-radius: 15px;
                  cursor: pointer;
                  width: 300px;
                  height: 450px;
                  display: flex;
                  flex-direction: column;
                  justify-content: space-between;
                  margin: 10px;
                "
                @click="openNewTab(app)"
              >
                <template
                  v-if="['t.co', 'twitter.com', 'x.com'].some((keyword) => app.link.includes(keyword))"
                >
                  <common-twitter-embed :tweet-url="app.link"></common-twitter-embed>
                </template>
                <template v-else>
                  <img
                    :src="app.image || app.json_data.image || app.json_data.imageSecureUrl"
                    class="bnw-image"
                    style="height: 300px; object-fit: contain; width: auto"
                  />
                  <q-card-section>
                    <div class="text-subtitle2 font-bold text-left">
                      {{ app.title }}
                    </div>
                    <div class="text-caption text-grey text-left">
                      {{ app.type }}
                    </div>
                  </q-card-section>
                </template>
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
import { useAppStore } from "@/store/appStore";
import '@/assets/style/custom-styles.css'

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

.category-hover {
    cursor: pointer;
    transition: color 0.3s;
  }

  .category-hover:hover {
    color: blue;
  }
.custom-tabs {
  background-color: transparent;
  box-shadow: none;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  text-align: left;
}

.custom-tab {
  font-weight: 600;
  font-size: 16px;
  color: #000;
  text-transform: uppercase;
  padding: 8px 16px;
  text-align: left;
  cursor: pointer;
}

.custom-tab.q-tab--active {
  background-color: #fff !important;
  color: #000 !important;
  box-shadow: none;
}

.q-tab-panels {
  padding: 0;
}

.category-tab-panel {
  padding: 16px;
  text-align: left; 
}

.card-left-align {
  display: flex;
  flex-direction: column;
  align-items: flex-start; 
  justify-content: space-between;
}

.bnw-image {
  filter: grayscale(100%);
  transition: filter 0.3s ease;
}

.bnw-image:hover {
  filter: grayscale(0%);
}
</style>

