<template>
  <div class="q-pa-md">
    <q-carousel
      v-model="slide"
      transition-prev="slide-right"
      transition-next="slide-left"
      swipeable
      animated
      control-color="amber"
      infinite
      :autoplay="autoplay"
      navigation
      padding
      arrows
      height="300px"
      class="bg-grey-9 shadow-2 rounded-borders"
    >
      <q-carousel-slide :name="1" class="column no-wrap">
        <div
          class="row fit justify-start items-center q-gutter-xs q-col-gutter no-wrap"
        >
          <q-img
            class="rounded-borders col-6 full-height"
            src="https://cdn.quasar.dev/img/mountains.jpg"
          />
          <div class="absolute-position col-6 full-height text-overlay">
            <div class="marginBottom">
              <p style="font-size: 40px; font-weight: 900">Look first</p>
              <p style="font-size: 40px; font-weight: 900">Then leap</p>
              <p style="font-size: 15px; font-weight: 600; width: 24rem">
                Explore the world of trading with our comprehensive tools and
                insights.
              </p>
            </div>
          </div>
          <q-img
            class="rounded-borders col-6 full-height"
            src="https://cdn.quasar.dev/img/parallax1.jpg"
          />
        </div>
      </q-carousel-slide>
      <q-carousel-slide :name="2" class="column no-wrap">
        <div
          class="row fit justify-start items-center q-gutter-xs q-col-gutter no-wrap"
        >
          <q-img
            class="rounded-borders col-6 full-height"
            src="https://cdn.quasar.dev/img/parallax2.jpg"
          />
          <div class="absolute-position col-6 full-height text-overlay">
            <div class="marginBottom">
              <p style="font-size: 40px; font-weight: 900">Look first</p>
              <p style="font-size: 40px; font-weight: 900">Then leap</p>
              <p style="font-size: 15px; font-weight: 600; width: 24rem">
                Explore the world of trading with our comprehensive tools and
                insights.
              </p>
            </div>
          </div>
          <q-img
            class="rounded-borders col-6 full-height"
            src="https://cdn.quasar.dev/img/quasar.jpg"
          />
        </div>
      </q-carousel-slide>
      <q-carousel-slide :name="3" class="column no-wrap">
        <div
          class="row fit justify-start items-center q-gutter-xs q-col-gutter no-wrap"
        >
          <q-img
            class="rounded-borders col-6 full-height"
            src="https://cdn.quasar.dev/img/cat.jpg"
          />
          <div class="absolute-position col-6 full-height text-overlay">
            <div class="marginBottom">
              <p style="font-size: 40px; font-weight: 900">Then text</p>
              <p style="font-size: 40px; font-weight: 900">Then boldly</p>
              <p style="font-size: 15px; font-weight: 600; width: 24rem">
                Stay informed with real-time market updates and expert analysis
              </p>
            </div>
          </div>
          <q-img
            class="rounded-borders col-6 full-height"
            src="https://cdn.quasar.dev/img/linux-avatar.png"
          />
        </div>
      </q-carousel-slide>
      <q-carousel-slide :name="4" class="column no-wrap">
        <div
          class="row fit justify-start items-center q-gutter-xs q-col-gutter no-wrap"
        >
          <q-img
            class="rounded-borders col-6 full-height"
            src="https://cdn.quasar.dev/img/material.png"
          />
          <div class="absolute-position col-6 full-height text-overlay">
            <div class="marginBottom">
              <p style="font-size: 40px; font-weight: 900">Look before</p>
              <p style="font-size: 40px; font-weight: 900">Leap boldly</p>
              <p style="font-size: 15px; font-weight: 600; width: 24rem">
                Join a community of traders who are changing the way we approach
                financial markets.
              </p>
            </div>
          </div>
          <q-img
            class="rounded-borders col-6 full-height"
            src="https://cdn.quasar.dev/img/donuts.png"
          />
        </div>
      </q-carousel-slide>
    </q-carousel>
  </div>
</template>

<script>
import { ref } from "vue";

export default {
  setup() {
    const slide = ref(1);
    const autoplay = ref(true);

    return {
      slide,
      autoplay,
    };
  },
};
</script>

<style>
.relative-position {
  position: relative;
}
.marginBottom{
  margin-bottom: 17px;
}

.absolute-position {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  display: flex;
  justify-content: center;
  align-items: center;
  background-color: rgba(0, 0, 0, 0.5);
  color: white;
  padding: 20px;
}

.text-overlay {
  text-align: center;
}
</style>
