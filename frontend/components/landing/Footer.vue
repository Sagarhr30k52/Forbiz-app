<template>
  <div style="background: black; color: white">
    <q-footer
      style="
        height: auto;
        background-color: black;
        color: white;
        padding: 10px 10px;
      "
      class="row"
    >
      <div class="col col-xl-2 col-lg-2 col-md-4 col-sm-6" style="color: black">
        <q-item-label class="text-subtitle1 text-white font-weight-bold" header
          >Products</q-item-label
        >
        <div class="row">
          <div class="col" v-for="(icon, index) in icons" :key="index" cols="4">
            <img
              class="bg-white rounded-borders q-mr-md"
              :src="icon.path"
              alt="Icon"
              style="width: 30px; height: 30px"
            />
          </div>
        </div>
      </div>

      <div class="col col-xl-3 col-lg-3 col-md-6 col-sm-6">
        <q-item-label class="text-subtitle1 text-white font-weight-bold" header
          >Products</q-item-label
        >
        <q-list dense>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">FAQ</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Shipping</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Returns</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Order Status</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white text-white"
                >Payment Options</q-item-label
              >
            </q-item-section>
          </q-item>
        </q-list>
      </div>

      <div class="col col-xl-3 col-lg-3 col-md-6 col-sm-6">
        <q-item-label class="text-subtitle1 text-white font-weight-bold" header
          >Company</q-item-label
        >
        <q-list dense>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Watch</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Bag</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Shoes</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Dress</q-item-label>
            </q-item-section>
          </q-item>
        </q-list>
      </div>

      <div class="col col-xl-3 col-lg-3 col-md-6 col-sm-6">
        <q-item-label class="text-subtitle1 text-white font-weight-bold" header
          >Community
        </q-item-label>
        <q-list dense>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Watch</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Bag</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Shoes</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Dress</q-item-label>
            </q-item-section>
          </q-item>
        </q-list>
      </div>
      <div class="col col-xl-3 col-lg-3 col-md-6 col-sm-6">
        <q-item-label class="text-white text-subtitle1 font-weight-bold" header
          >For business</q-item-label
        >
        <q-list dense>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Watch</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Bag</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Shoes</q-item-label>
            </q-item-section>
          </q-item>
          <q-item clickable tag="div" @click="navigateTo('#')">
            <q-item-section>
              <q-item-label class="text-white">Dress</q-item-label>
            </q-item-section>
          </q-item>
        </q-list>
      </div>
    </q-footer>
    <!-- </q-layout> -->
  </div>
</template>

<script setup>
import business from "/assets/images/business.png";
import social from "/assets/images/social-media.png";
import Xicon from "/assets/images/x.png";
import youtube from "/assets/images/youtube.png";
const icons = [
  {
    id: 1,
    path: business,
  },
  {
    id: 2,
    path: social,
  },
  {
    id: 3,
    path: Xicon,
  },
  {
    id: 4,
    path: youtube,
  },
];
</script>

<style scoped>
.bg-dark {
  background-color: #24262b;
}
.text-white {
  color: #ffffff;
}
</style>
