<template>
  <div class="q-mb-md">
    <q-btn
      color="secondary"
      icon-right="tune"
      label="Filter"
      @click="isOpenDialog = true"
    />
    <q-dialog v-model="isOpenDialog">
      <q-card style="width: 700px; max-width: 80vw">
        <q-card-section class="row items-center q-pb-none">
          <q-btn icon="close" flat round dense v-close-popup />
          <q-space />
          <div class="text-h6" style="font-size: 20px; font-weight: 600">
            Filter({{ 0 }})
          </div>
          <q-space />
        </q-card-section>
        <q-separator />

        <q-card-section style="max-height: 50vh" class="scroll">
          <div>
            <p style="font-weight: 700; margin-bottom: 1rem; font-size: 20px">
              What is your goal
            </p>
            <div class="cards-grid">
              <div
                v-for="(item, index) in cardsData"
                :key="index"
                class="square-card"
                :class="{ 'first-card': index === 0 }"
                v-show="item.visible"
              >
                <img
                  v-if="index !== 0"
                  :src="item.image"
                  alt=""
                  class="card-image"
                />
                <div class="content-wrapper">{{ item.text }}</div>
              </div>
            </div>
            <p style="margin-top: 10px; font-size: 17px; font-weight: 400">
              Get fit and live longer
            </p>
          </div>
          <q-separator />
          <div>
            <p style="font-weight: 700; margin-bottom: 1rem; font-size: 20px">
              What is your goal
            </p>
            <div class="cards-grid">
              <div
                v-for="(item, index) in cardsData"
                :key="index"
                class="square-card"
                :class="{ 'first-card': index === 0 }"
                v-show="item.visible"
              >
                <img
                  v-if="index !== 0"
                  :src="item.image"
                  alt=""
                  class="card-image"
                />
                <div class="content-wrapper">{{ item.text }}</div>
              </div>
            </div>
            <p style="margin-top: 10px; font-size: 17px; font-weight: 400">
              Get fit and live longer
            </p>
          </div>
          <div>
            <q-separator />
            <q-card-section style="max-height: 50vh" class="scroll">
              <p style="font-weight: 700; margin-bottom: 1rem; font-size: 20px">
                Gamification
              </p>
              <div class="cards-grid">
                <div
                  v-for="(item, index) in cardsData"
                  :key="index"
                  class="square-card"
                  :class="{ 'first-card': index === 0 }"
                  v-show="item.visible"
                >
                  <img
                    v-if="index !== 0"
                    :src="item.image"
                    alt=""
                    class="card-image"
                  />
                  <div class="content-wrapper">{{ item.text }}</div>
                </div>
              </div>
              <p style="margin-top: 10px; font-size: 17px; font-weight: 400">
                Get fit and live longer
              </p>
            </q-card-section>
          </div>
        </q-card-section>
        <q-separator />

        <q-card-actions class="card-actions">
          <q-btn
            flat
            label="Clear All"
            color="btn btn-nonBg  btn-round"
            class="left-btn"
            @click="isOpenDialog = false"
          />
          <q-btn
            flat
            label="Apply Filter"
            color="btn btn-primary btn-round"
            class="right-btn"
            @click="showApp"
          />
        </q-card-actions>
      </q-card>
    </q-dialog>
  </div>
</template>

<script setup>
import { ref } from "vue";

const isOpenDialog = ref(false);
// TODO: 0. Add props to show category filter & Type Filter
// TODO: 1. Add Category API via Store and show categories
// TODO: 2. Add Type API via Store & show types
const cardsData = ref([
  { text: "Any", visible: true, canHide: false },
  {
    image:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fgoals%2Feducational.png&w=48&q=30",
    text: "Philanthropy",
    visible: true,
    canHide: true,
  },
  {
    image:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fgoals%2Feducational.png&w=48&q=30",
    text: "Health",
    visible: true,
    canHide: true,
  },
  {
    image:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fgoals%2Feducational.png&w=48&q=30",
    text: "Self Improvement",
    visible: true,
    canHide: true,
  },
  {
    image:
      "https://gamifylist.com/_next/image?url=%2Fimages%2Fgoals%2Feducational.png&w=48&q=30",
    text: "Educational",
    visible: true,
    canHide: true,
  },
]);

const hideCard = (index) => {
  cardsData.value[index].visible = false;
};
</script>

<style>
.cards-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  grid-gap: 5px;
}

.square-card {
  height: 50px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0px 2px 4px rgba(0, 0, 0, 0.1);
  border-radius: 10px;
  padding: 10px;
  box-sizing: border-box;
  position: relative;
  gap: 10px;
}
.square-card:hover {
  background-color: #85878a;
  color: white;
  transition: 0.5s;
}
.first-card {
  grid-column: span 1;
  height: 50px;
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.card-image {
  width: 40px;
  height: 40px;
  margin-bottom: 10px;
}

.content-wrapper {
  text-align: center;
  font-size: 14px;
  font-weight: bold;
}
.card-actions {
  display: flex;
  justify-content: space-between;
  padding: 10px 16px;
}
.btn {
  appearance: none;
  -webkit-appearance: none;
  font-family: sans-serif;
  cursor: pointer;
  padding: 12px;
  min-width: 100px;
  border: 0px;
  -webkit-transition: background-color 100ms linear;
  -ms-transition: background-color 100ms linear;
  transition: background-color 100ms linear;
}

.btn:focus,
.btn.focus {
  outline: 0;
}

.btn-round {
  border-radius: 10px;
}

.btn-primary {
  background: #3498db;
  color: #ffffff;
}

.btn-primary:hover {
  background: #2980b9;
  color: #ffffff;
}

.btn-nonBg:hover {
  background: #2980b9;
  color: #ffffff;
}
</style>
