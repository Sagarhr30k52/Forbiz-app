<template>
  <div>
    <PostList :posts="samplePosts" />
  </div>
</template>

<script setup>
import { ref } from "vue";

const samplePosts = ref([
  {
    username: "sagar",
    avatar: "https://via.placeholder.com/32x32/666/white?text=V",
    image: "https://via.placeholder.com/500x300/333/666",
    content: "Check out my latest artwork! What do you think about this style?",
  },
  {
    username: "kapil",
    avatar: "https://via.placeholder.com/32x32/4CAF50/white?text=T",
    image: "https://via.placeholder.com/500x300/4CAF50/white",
    content: "Just visited this amazing place! The views were breathtaking.",
  },
  {
    username: "Dev",
    avatar: "https://via.placeholder.com/32x32/FF9800/white?text=F",
    image: "https://via.placeholder.com/500x300/FF9800/white",
    content: "Made this delicious recipe today - it turned out perfect!",
  },
  {
    username: "shubham",
    avatar: "https://via.placeholder.com/32x32/2196F3/white?text=G",
    content:
      "Just read about the new tech developments. The future is exciting!",
  },
  {
    username: "Raja",
    avatar: "https://via.placeholder.com/32x32/9C27B0/white?text=B",
    image: "https://via.placeholder.com/500x300/9C27B0/white",
    content:
      "Finished this book in one sitting. Highly recommend to all readers!",
  },
]);
</script>
