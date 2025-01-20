<template>
  <div class="row">
    <div class="col-12">
      <q-img
        src="https://static.tradingview.com/static/bundles/leo-look-768.1d2a29fb4592122e55cd.webp"
        no-native-menu
      >
        <div class="container-new">
          <p class="large-medium-text">
            Start now;<br />Grow limitless
          </p>
          <p style="font-size: 18px; font-weight: 400">
            News, Content, Data & Tools for Biz Fanatic #BizFanatic
          </p>
          <input type="search" placeholder="Search For Biz" />
        </div>
      </q-img>
    </div>

    <q-dialog v-model="showUrlDetails">
      <q-card style="width: 700px; max-width: 80vw" class="border-radius">
        <q-card-section class="row items-center q-pb-none">
          <div class="text-h6">URL Details</div>
          <q-space />
          <q-btn icon="close" flat round dense v-close-popup />
        </q-card-section>

        <q-card-section v-if="loading">
          <p>Loading....</p>
        </q-card-section>
        <q-card-section v-else>
          <p>URL: {{ metadata.link }}</p>
          <p>Title: {{ metadata.title }}</p>
          <p>Channel: {{ metadata.channel }}</p>
          <p>Type: {{ metadata.type }}</p>
          <p>Description: {{ metadata.description }}</p>
          <p>
            Category:
            <!-- <div class="inline-block"> -->
            <q-select
              filled
              v-model="metadata.category"
              :options="categoriesOptions"
              option-label="name"
              option-value="id"
              label="Filled"
            />
          </p>
          <q-card-actions class="justify-end">
            <q-btn
              color="white"
              text-color="black"
              label="Submit"
              class="search-btn"
              :disable="!metadata.category"
              @click="saveApp"
          /></q-card-actions>
        </q-card-section>
      </q-card>
    </q-dialog>
  </div>
</template>

<script setup>
import { useAppStore } from "@/store/appStore";
import { useLandingStore } from "@/store/landing";
import '@/assets/style/custom-styles.css'

const appStore = useAppStore();
const landingStore = useLandingStore();
const showUrlDetails = ref(false);
const loading = ref(false);
const metadata = ref({});
const $q = useQuasar();

const categoriesOptions = computed(() => appStore.categories);

const saveApp = async () => {
  if (metadata.value.link == "") return;
  metadata.value.category = metadata.value.category.id;
  const response = await landingStore.saveMainApplication(metadata.value);
  console.log({ response });
  if (response.id) {
    showUrlDetails.value = false;
    metadata.value = {};

    $q.notify({
      message: "Successfully submitted the data",
      color: "positive",
      position: "top-right",
      icon: "check",
    });
  }
  if (response.id) {
  } else {
  }
};

const submitAppUrl = async () => {
  if (metadata.value.link == "") return;
  showUrlDetails.value = true;
  loading.value = true;
  const apiKey = "aeb35fee-ccfd-4af1-be43-c89354a15fac";

  const url = `https://opengraph.io/api/1.1/site/${encodeURIComponent(
    metadata.value.link
  )}?app_id=${apiKey}`;

  try {
    const response = await fetch(url);
    const data = await response.json();
    console.log(data);

    metadata.value = {
      link: metadata.value.link,
      channel: data.hybridGraph.profileUsername || "-",
      distribution: "-",
      type: data.hybridGraph.type || "-",
      title: data.hybridGraph.title || "-",
      posting_time: data.hybridGraph?.articlePublishedTime || null,
      owner: "shared" || "-",
      description: data.hybridGraph.description || "-",
      json_data: data.hybridGraph || "-",
      image: data.hybridGraph.imageSecureUrl,
    };
  } catch (error) {
    console.error("Error fetching metadata:", error);
  } finally {
    loading.value = false;
    showUrlDetails.value = true;
  }
};
</script>
<style scoped>
.container-new {
  left: 10%;
  top: 30%;
  background: transparent;
}

input[type="search"] {
  padding: 1rem 2rem;
  border-radius: 2rem;
  border: none;
  outline: none;
  font-size: 1rem;
}

.search-btn {
  font-size: 1rem;
  border-radius: 2rem;
  padding: 0.9rem 1.5rem;
}

.large-medium-text {
  font-weight: bold; 
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
  font-size: 80px;
}

</style>
