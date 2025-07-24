<template>
  <TrendingCards :cards="trendingCards" is-industry-page></TrendingCards>
</template>

<script setup>
import { ref } from "vue";

const trendingCards = ref([
  {
    title: "dc comics",
    color: "yellow-9",
    badgeColor: "yellow-8",
    textColor: "black",
    image: null,
  },
  {
    title: "deltarune chapter 3",
    color: "brown-7",
    badgeColor: "brown-6",
    textColor: "white",
    image: "https://via.placeholder.com/60x40/grey",
  },
  {
    title: "ateez",
    color: "red-9",
    badgeColor: "red-8",
    textColor: "white",
    image: null,
  },
  {
    title: "aew dynamite",
    color: "purple-8",
    badgeColor: "purple-7",
    textColor: "white",
    image: null,
  },
]);
</script>

<style scoped></style>
