<template>
  <div class="q-pa-md">
    <div class="q-gutter-md">
      <q-carousel
        v-if="landingStore.slider.length > 0"
        v-model="slide"
        transition-prev="jump-right"
        transition-next="jump-left"
        swipeable
        animated
        control-color="white"
        prev-icon="arrow_left"
        next-icon="arrow_right"
        navigation-icon="radio_button_unchecked"
        navigation
        padding
        arrows
        height="300px"
        class="bg-purple text-white shadow-1 rounded-borders"
      >
        <q-carousel-slide
          v-for="(item, index) in landingStore.slider"
          :key="item.id"
          :name="`slide-${index}`"
          class="column no-wrap flex-center"
        >
          <img
            :src="item.image"
            alt="Slide image"
            class="q-mb-md"
            style="
              max-height: 200px;
              max-width: 200px;
              /* border-radius: 80px; */
              object-fit: contain;
            "
          />
          <div class="text-h6 q-mt-sm">{{ item.title }}</div>
          <div class="q-mt-xs text-center q-px-md">{{ item.text }}</div>
        </q-carousel-slide>
      </q-carousel>
    </div>
  </div>
</template>

<script setup>
import { useLandingStore } from "~/store/landing";

const slide = ref(null);

const landingStore = useLandingStore();

const getSlider = async () => {
  await landingStore.getSliderAPIFromAPI();
  if (landingStore.slider.length > 0) {
    slide.value = `slide-0`;
  }
};
onMounted(() => {
  getSlider();
});
</script>