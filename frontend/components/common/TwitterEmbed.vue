<script setup>
import { ref, onMounted } from "vue";

// Props to accept the Tweet URL
const props = defineProps({
  tweetUrl: {
    type: String,
    required: true,
  },
});

const tweetData = ref(null);
const errorMessage = ref("");

const fetchTweetData = async () => {
  try {
    // Fetch the oEmbed data
    const apiUrl = `https://publish.twitter.com/oembed?url=${encodeURIComponent(
      props.tweetUrl
    )}`;
    // const proxyUrl = `https://cors-anywhere.herokuapp.com/${apiUrl}`; // Use a CORS proxy
    tweetData.value = await $fetch(apiUrl);
  } catch (error) {
    console.error("Error loading tweet:", error);
    errorMessage.value = "Failed to load tweet.";
  }
};

onMounted(fetchTweetData);
</script>

<template>
  <div class="tweet-embed">
    <div v-if="errorMessage" class="error">{{ errorMessage }}</div>
    <div v-else-if="tweetData">
      <div v-html="tweetData.html"></div>
    </div>
    <div v-else>Loading tweet...</div>
  </div>
</template>

<style scoped>
.tweet-embed {
  margin: 1rem 0;
  text-align: center;
}
.error {
  color: red;
}
</style>
